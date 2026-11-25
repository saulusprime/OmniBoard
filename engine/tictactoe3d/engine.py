"""Motore dedicato del Filetto 3D: tattica delle minacce + alpha-beta iterativo.

Il minimax generico non regge 64 rami per livello; questo motore segue lo
schema del Gomoku, adattato alle 76 linee del cubo:

- **tattica esatta a ogni nodo**: chi muove vince subito se ha una linea a
  tre con la quarta cella libera; se l'avversario ha **due** celle vincenti
  diverse (una «forchetta») la posizione è persa; con una sola il blocco è
  forzato;
- **estensione delle mosse forzate**: un blocco obbligato non consuma
  profondità, così le sequenze di minacce (tre in linea → blocco → nuova
  minaccia…) si leggono fino alla forchetta finale anche a profondità bassa;
- **valutazione per linee**: ogni linea non contesa vale secondo quante
  pedine dello stesso giocatore contiene (pesi crescenti), aggiornata per
  DELTA alla posa;
- **approfondimento iterativo** con budget di tempo e ``jitter`` alla radice
  (finestra con margine pari al jitter, come Gomoku e Forza 4: i punteggi del
  pool sono esatti, mai bound).
"""

from __future__ import annotations

import random
import time

from .geometry import AT, LINES, N

_WIN = 1_000_000
_INF = 10**9
_K = 12  # rami per nodo dopo l'ordinamento
_K_ROOT = 20  # alla radice si guarda più largo
_MAX_PLY = 40  # tetto di sicurezza per le estensioni delle mosse forzate
# Valore di una linea con n pedine proprie e nessuna avversaria (indice n, 0-3).
_P = (0, 1, 6, 40)
# Le 16 celle su 7 linee (8 angoli + 8 centrali): le aperture naturali.
_STRONG = tuple(i for i in range(N) if len(AT[i]) == 7)


def _val(n0: int, n1: int) -> int:
    """Valore (per X) di una linea con n0 pedine di X e n1 di O."""
    if n0 and n1:
        return 0  # linea contesa: nessuno può più chiuderla
    if n0:
        return _P[min(n0, 3)]
    if n1:
        return -_P[min(n1, 3)]
    return 0


def _counts(board, line) -> tuple[int, int]:
    n0 = n1 = 0
    for i in line:
        v = board[i]
        if v == 0:
            n0 += 1
        elif v == 1:
            n1 += 1
    return n0, n1


def static_score(board, player: int) -> int:
    """Punteggio statico della posizione dal punto di vista di ``player``."""
    score0 = sum(_val(*_counts(board, line)) for line in LINES)
    return score0 if player == 0 else -score0


def _delta(board, cell: int, player: int) -> int:
    """Variazione del punteggio (per X) se ``player`` posa in ``cell``."""
    d = 0
    for li in AT[cell]:
        n0, n1 = _counts(board, LINES[li])
        after = _val(n0 + 1, n1) if player == 0 else _val(n0, n1 + 1)
        d += after - _val(n0, n1)
    return d


def winning_cells(board, player: int) -> set[int]:
    """Celle libere dove ``player`` completerebbe subito una linea."""
    out: set[int] = set()
    for line in LINES:
        own = free = 0
        hole = -1
        for i in line:
            v = board[i]
            if v is None:
                free += 1
                hole = i
            elif v == player:
                own += 1
            else:
                break
        else:
            if own == 3 and free == 1:
                out.add(hole)
    return out


def _ordered(board, empties, side: int, limit: int) -> list[int]:
    """Le celle migliori per ``side``: guadagno proprio + valore difensivo."""
    scored = []
    for c in empties:
        own = _delta(board, c, side)
        opp = _delta(board, c, 1 - side)
        gain = (own - opp) if side == 0 else (opp - own)  # entrambi in POV di X
        scored.append((gain, c))
    scored.sort(reverse=True)
    return [c for _g, c in scored[:limit]]


class _TimeUp(Exception):
    pass


class _Ctx:
    def __init__(self, deadline, stop):
        self.deadline = deadline
        self.stop = stop
        self.nodes = 0

    def tick(self):
        self.nodes += 1
        if (self.nodes & 31) == 0:
            if time.monotonic() > self.deadline:
                raise _TimeUp
            if self.stop is not None and self.stop.is_set():
                raise _TimeUp


def _negamax(ctx, board, side, ply, depth, alpha, beta, score0):
    ctx.tick()
    empties = [i for i in range(N) if board[i] is None]
    if not empties:
        return 0  # cubo pieno: patta
    if winning_cells(board, side):
        return _WIN - (ply + 1)  # linea chiusa subito da chi muove
    blocks = winning_cells(board, 1 - side)
    if len(blocks) > 1:
        return -(_WIN - (ply + 2))  # forchetta avversaria: persa
    forced = len(blocks) == 1
    if (depth <= 0 and not forced) or ply >= _MAX_PLY:
        return score0 if side == 0 else -score0
    # Il blocco obbligato non consuma profondità (estensione delle mosse forzate).
    pool = list(blocks) if forced else _ordered(board, empties, side, _K)
    next_depth = depth if forced else depth - 1
    best = -_INF
    for c in pool:
        d = _delta(board, c, side)
        board[c] = side
        score = -_negamax(ctx, board, 1 - side, ply + 1, next_depth, -beta, -alpha, score0 + d)
        board[c] = None
        if score > best:
            best = score
        if best > alpha:
            alpha = best
        if alpha >= beta:
            break
    return best


def best_move(game, state, time_limit=2.0, max_depth=8, jitter=0, stop=None):
    """La mossa migliore entro il budget; None solo senza mosse legali."""
    moves = game.legal_moves(state)
    if not moves:
        return None
    board = list(state.board)
    me = state.current
    empties = [i for i in range(N) if board[i] is None]
    if len(empties) == N:
        return random.choice(_STRONG)  # apertura: un angolo o una cella centrale

    wins = winning_cells(board, me)
    if wins:
        return min(wins)  # linea in una: inutile pensare
    blocks = winning_cells(board, 1 - me)
    root = sorted(blocks) if blocks else _ordered(board, empties, me, _K_ROOT)
    if len(root) == 1:
        return root[0]

    ctx = _Ctx(time.monotonic() + max(0.05, float(time_limit)), stop)
    score0 = static_score(board, 0)
    margin = int(jitter) + 1
    best_scored: list[tuple[float, int]] = []
    try:
        for depth in range(1, max_depth + 1):
            scored = []
            alpha = -_INF
            for c in root:
                d = _delta(board, c, me)
                board[c] = me
                beta = _INF if alpha == -_INF else -alpha + margin + 1
                score = -_negamax(ctx, board, 1 - me, 1, depth - 1, -_INF, beta, score0 + d)
                board[c] = None
                scored.append((score, c))
                if score > alpha:
                    alpha = score
            best_scored = scored  # profondità COMPLETATA: si può usare
            if alpha >= _WIN - 100:
                break  # vittoria forzata trovata
    except _TimeUp:
        # Il tempo può scadere fra posa e ritiro: ``board`` resta sporca, ma da
        # qui in poi non si usa più (i punteggi validi sono in best_scored).
        pass
    if not best_scored:
        return root[0]

    top = max(s for s, _c in best_scored)
    pool = [c for s, c in best_scored if s >= top - jitter]
    return random.choice(pool) if len(pool) > 1 else pool[0]
