def create_board():
    board = [
        ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
        ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
        ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"],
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

def parse_move(move):
    col = "abcdefgh".index(move[0])
    row = 8 - int(move[1])
    return row, col

board = create_board()
print_board(board)

print(parse_move("e2"))
print(parse_move("g3"))