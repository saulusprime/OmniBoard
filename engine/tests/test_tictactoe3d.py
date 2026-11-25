"""Test del Filetto 3D (tris 4×4×4) e del suo motore dedicato."""

import random
import time
from collections import Counter

import pytest

from engine.tictactoe3d import LINES, TicTacToe3D, cell, coords
from engine.tictactoe3d import engine as eng


def _play(game, moves):
    state = game.initial_state()
    for m in moves:
        state = game.apply(state, m)
    return state


def _position(x_cells, o_cells, current=0):
    """Stato costruito a mano: pedine di X e di O in coordinate (z, r, c)."""
    board = [None] * 64
    for p in x_cells:
        board[cell(*p)] = 0
    for p in o_cells:
        board[cell(*p)] = 1
    return TicTacToe3D().deserialize_state({"board": board, "current": current})


def test_geometry_cube_has_76_lines_and_quadrant_layout():
    assert len(LINES) == 76
    assert all(len(set(line)) == 4 for line in LINES)
    # Angoli e celle centrali stanno su 7 linee, tutte le altre su 4.
    incidence = Counter(sum(i in line for line in LINES) for i in range(64))
    assert incidence == {7: 16, 4: 48}
    # Indice ↔ coordinate: biiezione, e ogni livello è un quadrante 4×4 dell'8×8.
    assert sorted(cell(z, r, c) for z in range(4) for r in range(4) for c in range(4)) == list(
        range(64)
    )
    assert all(
        coords(cell(z, r, c)) == (z, r, c) for z in range(4) for r in range(4) for c in range(4)
    )
    assert cell(0, 0, 0) == 0 and cell(1, 0, 0) == 4 and cell(2, 0, 0) == 32 and cell(3, 3, 3) == 63


def test_initial_state_moves_and_notation():
    game = TicTacToe3D()
    state = game.initial_state()
    assert game.rows == 8 and game.cols == 8 and game.move_type == "cell"
    assert state.current == 0 and len(game.legal_moves(state)) == 64
    state = game.apply(state, cell(1, 2, 3))
    assert state.board[cell(1, 2, 3)] == 0 and state.current == 1
    assert game.describe_move(game.initial_state(), cell(1, 2, 3)) == "L2:d3"
    assert game.view_board(state)[cell(1, 2, 3)] == "X"
    with pytest.raises(ValueError):
        game.apply(state, cell(1, 2, 3))  # cella occupata


@pytest.mark.parametrize(
    "line",
    [
        [(z, 1, 2) for z in range(4)],  # pilastro verticale
        [(k, k, k) for k in range(4)],  # diagonale del cubo
        [(2, k, 3 - k) for k in range(4)],  # antidiagonale del livello 3
        [(k, 3 - k, 1) for k in range(4)],  # diagonale di un piano verticale
    ],
)
def test_any_of_the_76_lines_wins(line):
    game = TicTacToe3D()
    # O risponde sempre nel livello 4, in celle che non formano mai una linea.
    o_replies = [cell(3, 0, 0), cell(3, 0, 2), cell(3, 2, 1)]
    moves = []
    for k, p in enumerate(line):
        moves.append(cell(*p))
        if k < 3:
            moves.append(next(m for m in o_replies if m not in moves))
            o_replies.remove(moves[-1])
    state = _play(game, moves)
    assert game.is_terminal(state)
    assert game.outcome(state).winner == 0
    assert game.legal_moves(state) == []


def test_render_text_shows_free_cell_ids_for_api_players():
    game = TicTacToe3D()
    text = game.render_text(_play(game, [cell(0, 0, 0)]))
    assert text.startswith("Livello 1 (in basso)")
    assert "Livello 4" in text
    assert "  X" in text  # la pedina posata
    assert " 63" in text and " 32" in text  # ID delle celle libere, anche non consecutivi


def test_engine_takes_the_immediate_win():
    game = TicTacToe3D()
    # X ha tre pedine sul pilastro (a1) dei livelli 1-3: la quarta vince.
    state = _position([(0, 0, 0), (1, 0, 0), (2, 0, 0)], [(0, 3, 3), (1, 3, 3), (2, 2, 1)])
    move = game.engine_move(state, time_limit=0.05)
    assert move == cell(3, 0, 0)


def test_engine_blocks_the_only_threat():
    game = TicTacToe3D()
    # O minaccia la diagonale del cubo; X (al tratto) non ha linee da chiudere.
    state = _position([(0, 0, 3), (1, 2, 0), (3, 0, 1)], [(0, 0, 0), (1, 1, 1), (2, 2, 2)])
    assert game.engine_move(state, time_limit=0.05) == cell(3, 3, 3)


def test_engine_builds_a_fork_when_available():
    game = TicTacToe3D()
    # Nel livello 1, X ha due pedine sulla riga 1 e due sulla colonna c: la
    # cella c1 apre DUE minacce insieme (forchetta), e O non può pararle entrambe.
    state = _position(
        [(0, 0, 0), (0, 0, 1), (0, 1, 2), (0, 2, 2)],
        [(3, 0, 0), (3, 0, 3), (3, 3, 0), (2, 1, 1)],
    )
    move = game.engine_move(state, time_limit=0.5)
    board = list(state.board)
    board[move] = 0
    assert len(eng.winning_cells(board, 0)) >= 2


def test_engine_respects_the_time_budget_and_has_no_move_when_over():
    game = TicTacToe3D()
    random.seed(3)
    state = game.initial_state()
    for _ in range(6):
        state = game.apply(state, random.choice(game.legal_moves(state)))
    started = time.monotonic()
    move = game.engine_move(state, time_limit=0.1)
    assert move in game.legal_moves(state)
    assert time.monotonic() - started < 1.0
    finished = _position([(z, 0, 0) for z in range(4)], [(z, 3, 3) for z in range(3)], current=1)
    assert game.engine_move(finished, time_limit=0.05) is None


def test_engine_beats_random_play():
    game = TicTacToe3D()
    random.seed(11)
    state = game.initial_state()
    while not game.is_terminal(state):
        if state.current == 1:
            move = game.engine_move(state, time_limit=0.05)
        else:
            move = random.choice(game.legal_moves(state))
        state = game.apply(state, move)
    assert game.outcome(state).winner == 1
