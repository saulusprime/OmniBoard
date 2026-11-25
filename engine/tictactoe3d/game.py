"""Filetto 3D (tris 4×4×4): regole del gioco.

Due giocatori, 0 = X (muove per primo) e 1 = O, in un cubo di 4 livelli 4×4.
Una mossa è una **cella** libera (0-63, layout a quadranti: v. ``geometry``),
senza gravità: si può posare a qualunque livello. Vince chi occupa per primo
una delle **76 linee** di quattro celle (righe, colonne, pilastri verticali,
diagonali di piano e le 4 diagonali del cubo); cubo pieno senza linee = patta.
Lo stato (immutabile) è in ``state.py``.
"""

from __future__ import annotations

from ..common.game import Game
from ..common.outcome import Outcome
from .geometry import COLS, FILES, ROWS, SIZE, N, cell, notation, winner
from .state import TicTacToe3DState


class TicTacToe3D(Game):
    code = "tictactoe3d"
    name = "Filetto 3D"
    is_stochastic = False
    rows = ROWS
    cols = COLS
    move_type = "cell"
    # Vista a piani (frontend, GIF): l'8×8 è diviso in 4 quadranti, uno per livello.
    board_layout = "quadrants"
    # Ripiego di emergenza del minimax generico: con 64 rami serve il motore
    # dedicato (``engine_move``), che il giocatore locale preferisce da solo.
    search_depth = 1

    def initial_state(self) -> TicTacToe3DState:
        return TicTacToe3DState(board=(None,) * N, current=0)

    def current_player(self, state: TicTacToe3DState) -> int:
        return state.current

    def legal_moves(self, state: TicTacToe3DState):
        if self.is_terminal(state):
            return []
        return [i for i, v in enumerate(state.board) if v is None]

    def apply(self, state: TicTacToe3DState, move: int) -> TicTacToe3DState:
        if not 0 <= move < N or state.board[move] is not None:
            raise ValueError("Mossa non valida: cella occupata o fuori dal cubo")
        board = list(state.board)
        board[move] = state.current
        return TicTacToe3DState(board=tuple(board), current=1 - state.current)

    def is_terminal(self, state: TicTacToe3DState) -> bool:
        return winner(state.board) is not None or all(v is not None for v in state.board)

    def outcome(self, state: TicTacToe3DState) -> Outcome:
        return Outcome(winner=winner(state.board))

    # ----- Serializzazione e presentazione -----
    def serialize_state(self, state: TicTacToe3DState) -> dict:
        return {"board": list(state.board), "current": state.current}

    def deserialize_state(self, data: dict) -> TicTacToe3DState:
        return TicTacToe3DState(board=tuple(data["board"]), current=data["current"])

    def render_text(self, state: TicTacToe3DState) -> str:
        # Per i prompt delle IA via API: ogni livello come griglia 4×4 in cui le
        # celle libere mostrano il proprio ID di mossa (gli ID non sono
        # consecutivi dentro un livello: senza, l'IA non saprebbe sceglierli).
        out = []
        for z in range(SIZE):
            out.append(f"Livello {z + 1}" + (" (in basso)" if z == 0 else ""))
            out.append("    " + " ".join(f"{f:>3}" for f in FILES))
            for r in range(SIZE):
                cells = []
                for c in range(SIZE):
                    i = cell(z, r, c)
                    v = state.board[i]
                    cells.append(f"{'X' if v == 0 else 'O' if v == 1 else i:>3}")
                out.append(f"{r + 1:>3} " + " ".join(cells))
        return "\n".join(out)

    def describe_move(self, state: TicTacToe3DState, move: int) -> str:
        return notation(move)

    def engine_move(
        self,
        state: TicTacToe3DState,
        history=None,
        time_limit=2.0,
        max_depth=8,
        style=None,
        jitter=0,
        tt=None,
        stop=None,
    ):
        """Mossa dal motore dedicato (tattica delle minacce + alpha-beta iterativo)."""
        from . import engine

        # Il jitter della piattaforma è in CENTIPEDONI scacchistici (100 = un
        # pedone); qui una linea a tre aperta vale 40: scala comparabile.
        return engine.best_move(
            self, state, time_limit=time_limit, max_depth=max_depth, jitter=jitter, stop=stop
        )

    def heuristic(self, state: TicTacToe3DState, player: int) -> float:
        """Valutazione leggera per il SOLO ripiego generico (linee del cubo)."""
        from . import engine

        return float(engine.static_score(state.board, player))
