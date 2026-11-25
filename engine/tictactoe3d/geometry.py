"""Geometria del cubo 4×4×4 del Filetto 3D.

Coordinate di gioco ``(z, r, c)``: ``z`` è il **livello** (0 = il piano più in
basso nella vista 3D), ``r`` la riga dall'alto e ``c`` la colonna, tutti 0-3.

L'indice di cella (0-63) è quello di un tavoliere **8×8 a quadranti**: ogni
livello occupa un quadrante 4×4 (livello 1 in alto a sinistra, 2 in alto a
destra, 3 in basso a sinistra, 4 in basso a destra). Così la vista a piani del
frontend è una normale griglia ``rows×cols`` e l'indice della cella coincide con
la posizione del bottone nel DOM — la stessa convenzione di tutti gli altri giochi.
"""

from __future__ import annotations

from itertools import product

SIZE = 4
ROWS = 8
COLS = 8
N = SIZE**3  # 64
FILES = "abcd"


def cell(z: int, r: int, c: int) -> int:
    """Indice (0-63) della cella al livello ``z``, riga ``r``, colonna ``c``."""
    return ((z // 2) * SIZE + r) * COLS + (z % 2) * SIZE + c


def coords(i: int) -> tuple[int, int, int]:
    """Coordinate ``(z, r, c)`` dell'indice di cella ``i`` (inversa di ``cell``)."""
    gr, gc = divmod(i, COLS)
    return (gr // SIZE) * 2 + gc // SIZE, gr % SIZE, gc % SIZE


def _build_lines() -> tuple[tuple[int, ...], ...]:
    # 13 direzioni (canoniche: la prima componente non nulla è positiva); una
    # linea vincente attraversa il cubo da faccia a faccia, quindi conta solo
    # chi parte da una cella e resta dentro per 4 passi.
    dirs = [d for d in product((-1, 0, 1), repeat=3) if d != (0, 0, 0)]
    dirs = [d for d in dirs if next(x for x in d if x != 0) > 0]
    seen: set[frozenset[int]] = set()
    lines: list[tuple[int, ...]] = []
    for dz, dr, dc in dirs:
        for z, r, c in product(range(SIZE), repeat=3):
            pts = [(z + k * dz, r + k * dr, c + k * dc) for k in range(SIZE)]
            if all(0 <= a < SIZE for p in pts for a in p):
                key = frozenset(cell(*p) for p in pts)
                if key not in seen:
                    seen.add(key)
                    lines.append(tuple(cell(*p) for p in pts))
    return tuple(lines)


LINES = _build_lines()  # 76 linee: 48 rette, 24 diagonali di piano, 4 del cubo

_at: list[list[int]] = [[] for _ in range(N)]
for _li, _line in enumerate(LINES):
    for _c in _line:
        _at[_c].append(_li)
# Indici delle linee passanti per ogni cella (7 per angoli e centro, 4 per le altre).
AT: tuple[tuple[int, ...], ...] = tuple(tuple(x) for x in _at)


def winner(board) -> int | None:
    """0 o 1 se un giocatore occupa un'intera linea; altrimenti None."""
    for a, b, c, d in LINES:
        v = board[a]
        if v is not None and v == board[b] == board[c] == board[d]:
            return v
    return None


def winning_line(board) -> tuple[int, ...] | None:
    """La prima linea completa (per evidenziarla), oppure None."""
    for line in LINES:
        v = board[line[0]]
        if v is not None and all(board[i] == v for i in line):
            return line
    return None


def notation(i: int) -> str:
    """Notazione di una cella: ``L2:b3`` = livello 2, colonna b, riga 3."""
    z, r, c = coords(i)
    return f"L{z + 1}:{FILES[c]}{r + 1}"
