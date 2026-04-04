# Create an image of a board and return it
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

# Print the board with enumeration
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

# Parse a move into coordinates
def parse_move(move):
    col = "abcdefgh".index(move[0])
    row = 8 - int(move[1])
    return row, col

# Create a parser for moves
def make_move(board, from_square, to_square):
    col_from = "abcdefgh".index(from_square[0])
    row_from = 8 - int(from_square[1])

    col_to = "abcdefgh".index(to_square[0])
    row_to = 8 - int(to_square[1])
    
    board[row_to][col_to] = board[row_from][col_from]
    board[row_from][col_from] = " "

board = create_board()
print_board(board)

make_move(board, "e2", "e4")
print_board(board)