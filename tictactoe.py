import random

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * (4 * len(row) - 1))

def check_winner(board, player):
    n = len(board)

    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(n):
        if all(board[row][col] == player for row in range(n)):
            return True

    if all(board[i][i] == player for i in range(n)) or all(board[i][n-i-1] == player for i in range(n)):
        return True

    return False

def is_full(board):
    for row in board:
        if ' ' in row:
            return False
    return True

def get_available_moves(board):
    available_moves = []
    n = len(board)

    for i in range(n):
        for j in range(n):
            if board[i][j] == ' ':
                available_moves.append((i, j))
    return available_moves

def agent_move(board):
    available_input = get_available_moves(board)
    return random.choice(available_input)

def tic_tac_toe():
    n = int(input("Enter board dimension (N): "))

    board = [[' ' for _ in range(n)] for _ in range(n)]

    current_player = 'X'
    human_player = 'O'

    print("Welcome to Tic-Tac-Toe!")
    print("Enter your move as two numbers separated by space (e.g., '1 2' for row 1, column 2)")
    print_board(board)

    while True:
        if current_player == 'X':
            move = agent_move(board)
            print("Agent move:", move)

        else:
            try:
                move_input = input("Enter your row and column : ")
                move = tuple(map(int, move_input.split()))

                if len(move) != 2 or not (0 <= move[0] < n and 0 <= move[1] < n):
                    raise ValueError

            except ValueError:
                print(f"Invalid input. Enter two numbers between 0 and {n-1}.")
                continue

        if board[move[0]][move[1]] == ' ':
            board[move[0]][move[1]] = current_player
            print_board(board)

        else:
            print("Invalid move. That spot is already taken. Try again.")
            continue

        if check_winner(board, current_player):
            print(current_player, "wins!")
            break

        if is_full(board):
            print("It's a draw!")
            break

        current_player = 'O' if current_player == 'X' else 'X'


tic_tac_toe()