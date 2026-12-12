import random

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board,player):
    for row in board:
        if row[0]==row[1]==row[2]==player:
            return True

    for col in range(3):
        if board[0][col]==board[1][col]==board[2][col]==player:
            return True

    if board[0][0]==board[1][1]==board[2][2]==player or board[0][2]==board[1][1]==board[2][0]==player:
        return True

    return False

def is_full(board):
    for row in board:
        if ' ' in row:
            return False
    return True

def get_available_moves(board):
    available_moves = []

    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                available_moves.append((i, j))
    return available_moves

def agent_move(board):
    available_input = get_available_moves(board)
    return random.choice(available_input)

def tic_tac_toe():
    board = [[' ', ' ', ' '],
             [' ', ' ', ' '],
             [' ', ' ', ' ']]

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

                if len(move) != 2 or not (0 <= move[0] <= 2 and 0 <= move[1] <= 2):
                    raise ValueError

            except ValueError:
                print("Invalid input. Enter two numbers between 0 and 2.")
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