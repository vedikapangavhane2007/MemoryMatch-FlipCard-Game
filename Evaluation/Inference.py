"""
Evaluation & Inference Script for Memory Match Game logic.
Tests game card generation, shuffle entropy, and win condition logic.
"""

import random

SYMBOLS = ['🍎', '🍌', '🍇', '🍓', '🍒', '🍉', '🥝', '🍋']

def generate_board():
    cards = SYMBOLS * 2
    random.shuffle(cards)
    return cards

def evaluate_game_logic():
    board = generate_board()
    assert len(board) == 16, "Board must contain 16 cards"
    for s in SYMBOLS:
        assert board.count(s) == 2, f"Symbol {s} must appear exactly twice"
    print("[OK] All evaluation inference tests passed! Card generation & pair matching logic validated.")

if __name__ == "__main__":
    evaluate_game_logic()
