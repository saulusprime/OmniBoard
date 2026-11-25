"""Filetto 3D (tris 4×4×4)."""

from .game import TicTacToe3D
from .geometry import COLS, LINES, ROWS, cell, coords
from .state import TicTacToe3DState

__all__ = ["COLS", "LINES", "ROWS", "TicTacToe3D", "TicTacToe3DState", "cell", "coords"]
