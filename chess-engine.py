def create_board():
    board = [
        ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
        ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"],
        ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
    ]
    return board

def print_board(board):
    for row in board:
        print(" ".join(row))

board = create_board()
print_board(board)