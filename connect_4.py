# Connect_Four
#hello
# Board setup
rows = 6
cols = 7
player = 'X'
board = [['.' for _ in range(cols)] for _ in range(rows)]

# Print the game board
def print_board(board):
    for row in board:
        print(' '.join(row))
    print(' '.join(str(i) for i in range(len(board[0]))))  # Column numbers

# Check for horizontal win
def check_horizontal_win(row, col, player):
    count = 1

    c = col - 1
    while c >= 0 and board[row][c] == player:
        count += 1
        c -= 1

    # Check right
    c = col + 1
    while c < cols and board[row][c] == player:
        count += 1
        c += 1

    if count >= 4:
        return True
    else:
        return False

# Game loop
while True:
    print_board(board)
    print_board(board)

    try:
        col = int(input(f"Player {player}, choose a column (0-6): "))
        if not (0 <= col < cols):
            print("Invalid column. Try again.")
            continue
    except ValueError:
        print("Please enter a valid number.")
        continue

    # Place the disc in the chosen column
    for row in range(5, -1, -1):
        if board[row][col] == '.':
            board[row][col] = player
            placed_row = row  # Save the row where the disc landed
            break

    # Check for win
    if check_horizontal_win(placed_row, col, player):
        print_board(board)
        print(f"Player {player} wins!")
        break

    # Switch player
    if player == 'X':
        player = 'O'
    else:
        player = 'X'


