"""Stato immutabile di una partita di Filetto 3D."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TicTacToe3DState:
    board: tuple  # 64 celle (layout 8×8 a quadranti, v. game.py): 0 (X), 1 (O) o None
    current: int  # giocatore di turno: 0 o 1
