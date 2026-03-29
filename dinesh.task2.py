import math

# Create board
board = [" " for _ in range(9)]

# Print board
def print_board():
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

# Check winner
def check_winner(b, player):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # columns
        [0,4,8],[2,4,6]           # diagonals
    ]
    for condition in win_conditions:
        if b[condition[0]] == b[condition[1]] == b[condition[2]] == player:
            return True
    return False

# Check draw
def is_draw(b):
    return " " not in b

# Minimax algorithm
def minimax(b, depth, is_maximizing):
    if check_winner(b, "O"):  # AI
        return 1
    if check_winner(b, "X"):  # Player
        return -1
    if is_draw(b):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth + 1, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth + 1, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

# Player move
def player_move():
    while True:
        try:
            pos = int(input("Enter position (1-9): ")) - 1
            if pos >= 0 and pos < 9 and board[pos] == " ":
                board[pos] = "X"
                break
            else:
                print("Invalid move! Try again.")
        except:
            print("Enter a number between 1 and 9.")

# Game loop
def play_game():
    print("Tic-Tac-Toe Game")
    print("You are X, AI is O")
    print("Positions are like this:")
    print("1 | 2 | 3")
    print("4 | 5 | 6")
    print("7 | 8 | 9")

    while True:
        print_board()
        player_move()

        if check_winner(board, "X"):
            print_board()
            print("🎉 You win!")
            break

        if is_draw(board):
            print_board()
            print("It's a draw!")
            break

        print("AI is making a move...")
        ai_move()

        if check_winner(board, "O"):
            print_board()
            print("😢 AI wins!")
            break

        if is_draw(board):
            print_board()
            print("It's a draw!")
            break

# Run game
play_game()
