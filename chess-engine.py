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
    for i, row in enumerate(board):
        row_number = 8-i
        printed_row = []
        for piece in row:
            if piece == " ":
                printed_row.append(". ")
            else:
                printed_row.append(piece)
        print(row_number, " ".join(printed_row))
    print("  a  b  c  d  e  f  g  h")

board = create_board()
print_board(board)