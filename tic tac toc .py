# Tic-Tac-Toe Game

board = [" " for _ in range(9)]


def print_board():
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print("\n")


def print_positions():
    print("\nChoose positions like this:\n")
    print(" 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9")
    print()


def check_winner(player):
    win_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combo in win_positions:
        if all(board[pos] == player for pos in combo):
            return True
    return False


def is_draw():
    return " " not in board


def play_game():
    current_player = "X"

    print("=== TIC TAC TOE ===")
    print_positions()

    while True:
        print_board()

        try:
            move = int(input(f"Player {current_player}, choose (1-9): ")) - 1

            if move < 0 or move > 8:
                print("Please choose a number between 1 and 9.")
                continue

            if board[move] != " ":
                print("That position is already taken!")
                continue

            board[move] = current_player

            if check_winner(current_player):
                print_board()
                print(f"🎉 Player {current_player} wins!")
                break

            if is_draw():
                print_board()
                print("🤝 It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("Please enter a valid number.")


play_game()