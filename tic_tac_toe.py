import random


def check_winner(board):
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]

    for combination in winning_combinations:
        if board[combination[0]] == board[combination[1]] == board[combination[2]] != " ":
            return board[combination[0]]

    if " " not in board:
        return "Draw"

    return None


def show_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])
    print()


def winning_move(board, computer_pick):
    for position in range(9):
        if board[position] == " ":
            board[position] = computer_pick
            if check_winner(board) == computer_pick:
                return position
            board[position] = " "
    return None


def blocking_move(board, player_pick):
    for position in range(9):
        if board[position] == " ":
            board[position] = player_pick
            if check_winner(board) == player_pick:
                return position
            board[position] = " "
    return None


def minimax(board, computer_pick, player_pick, current_turn):
    winner = check_winner(board)

    if winner == computer_pick:
        return 1
    elif winner == player_pick:
        return -1
    elif winner == "Draw":
        return 0

    if current_turn == "computer":
        best_score = -float("inf")

        for position in range(9):
            if board[position] == " ":
                board[position] = computer_pick
                score = minimax(board, computer_pick, player_pick, "player")
                board[position] = " "
                if score > best_score:
                    best_score = score
        return best_score
    else:
        best_score = float("inf")

        for position in range(9):

            if board[position] == " ":
                board[position] = player_pick
                score = minimax(board, computer_pick, player_pick, "computer")
                board[position] = " "
                if score < best_score:
                    best_score = score
        return best_score


def best_move(board, computer_pick, player_pick):
    best_score = -float("inf")
    best_position = None

    for position in range(9):
        if board[position] == " ":
            board[position] = computer_pick
            score = minimax(board, computer_pick, player_pick, "player")
            board[position] = " "

            if score > best_score:
                best_score = score
                best_position = position
    return best_position


def play_computer():
    while True:

        while True:
            symbol = (input("choose your symbol: X or O: "))

            if symbol.upper() == "X":

                player_pick = "X"
                computer_pick = "O"
                current_turn = "player"
                print("you pick X \nyou make the first move!")

                break

            elif symbol.upper() == "O":

                player_pick = "O"
                computer_pick = "X"
                current_turn = "computer"

                print("you pick O \ncomputer make the first move!")
                break

            else:
                print("invalid input! please enter X or O")

        board = [" " for _ in range(9)]
        game_running = True

        while game_running:

            show_board(board)

            if current_turn == "player":
                while True:
                    try:
                        position = int(
                            input("pick a position from 1-9 to place your symbol: ")) - 1
                        if position < 0 or position > 8:
                            print("please choose a number between 1-9")
                            continue
                        while board[position] != " ":
                            print(
                                "Position is already taken! please choose an empty position")
                            position = int(
                                input("pick another position: ")) - 1

                        board[position] = player_pick
                        current_turn = "computer"
                        break

                    except ValueError:
                        print("Invalid input! Please enter a number.")
                    continue

            elif current_turn == "computer":
                winning_position = winning_move(board, computer_pick)

                if winning_position is not None:
                    computer_position = winning_position
                else:
                    blocking_position = blocking_move(board, player_pick)

                    if blocking_position is not None:
                        computer_position = blocking_position

                    else:
                        computer_position = best_move(
                            board, computer_pick, player_pick)

                board[computer_position] = computer_pick

                print("computer placed", computer_pick,
                      "at position", computer_position + 1)

                current_turn = "player"

            winner = check_winner(board)
            if winner is not None:
                show_board(board)

                if winner == "Draw":
                    print("It's a draw! 🤝")

                elif winner == computer_pick:
                    print("Computer wins! 🎉")

                else:
                    print("Congratulations!!! \nyou, win! 🎉")
                game_running = False

        while True:
            play_again = input("Return to main menu? Yes/No:   ")
            if play_again.lower() == "yes":
                return

            elif play_again.lower() == "no":
                print("thanks for playing!")
                exit()

            else:
                print("input a valid answer...YES or NO")


def play_pvp():
    print("player vs player enabled")
    while True:

        while True:
            symbol = (input("player 1, choose your symbol: X or O: "))

            if symbol.upper() == "X":

                player1_pick = "X"
                player2_pick = "O"
                current_turn = "player1"

                print("player1 pick X \nplayer 1 make the first move!")

                break

            elif symbol.upper() == "O":

                player1_pick = "O"
                player2_pick = "X"
                current_turn = "player2"

                print("player 1 pick O \nplayer 2 make the first move!")
                break

            else:
                print("invalid input! please enter X or O")

        board = [" " for _ in range(9)]
        game_running = True

        while game_running:

            show_board(board)

            if current_turn == "player1":
                while True:
                    try:
                        position = int(
                            input("player 1, pick a position from 1-9 to place your symbol: ")) - 1
                        if position < 0 or position > 8:
                            print("player 1, please choose a number between 1-9")
                            continue
                        while board[position] != " ":
                            print(
                                "Position is already taken! player 1, please choose an empty position")
                            position = int(
                                input("player 1, pick another position: ")) - 1

                        board[position] = player1_pick

                        current_turn = "player2"
                        break

                    except ValueError:
                        print("Invalid input! Please enter a number.")

            elif current_turn == "player2":
                while True:
                    try:
                        position = int(
                            input("player 2, pick a position from 1-9 to place your symbol: ")) - 1
                        if position < 0 or position > 8:
                            print("player 2, please choose a number between 1-9")
                            continue
                        while board[position] != " ":
                            print(
                                "Position is already taken! player 2, please choose an empty position")
                            position = int(
                                input("player 2, pick another position: ")) - 1

                        board[position] = player2_pick

                        current_turn = "player1"
                        break

                    except ValueError:
                        print("Invalid input! Please enter a number.")
                        
            winner = check_winner(board)
            if winner is not None:
                show_board(board)

                if winner == "Draw":
                    print("It's a draw! 🤝")

                elif winner == player1_pick:
                    print("player 1 wins! 🎉")

                else:
                    print("player 2 wins! 🎉")
                break

        while True:
            play_again = input("Return to main menu? Yes/No?;  ")
            if play_again.lower() == "yes":
                return

            elif play_again.lower() == "no":
                print("thanks for playing!")
                exit()

            else:
                print("input a valid answer...YES or NO")


while True:
    print("\n=========================")
    print("Welcome to Tic-Tac-Toe 🎮")
    print("=========================")
    print("choose game mode")
    print("1. player vs player")
    print()
    print("2. player vs computer")

    try:
        game_mode = int(input("choose 1 or 2: "))
        if game_mode == 1:
            play_pvp()

        elif game_mode == 2:
            play_computer()

        else:
            print("invalid input! please enter 1 or 2")

    except ValueError:
        print("invalid input! please enter a number")
