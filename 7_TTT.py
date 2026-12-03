# Q7. Tic-Tac-Toe using Heuristic Function

def display(board):
    print()
    for i in range(3):
        print(" | ".join(board[i * 3:(i + 1) * 3]))
        if i < 2:
            print("---------")
    print()


def winner(board, player):
    combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    return any(all(board[i] == player for i in combo)
               for combo in combinations)


def heuristic(board):
    if winner(board, "O"):
        return 10

    if winner(board, "X"):
        return -10

    return 0


def computer_move(board):
    best_score = -1000
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = heuristic(board)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is None:
        for i in range(9):
            if board[i] == " ":
                best_move = i
                break

    return best_move


board = [" "] * 9

for turn in range(9):

    display(board)

    if turn % 2 == 0:
        move = int(input("Enter position for X (1-9): ")) - 1

        if board[move] != " ":
            print("Invalid move")
            continue

        board[move] = "X"

        if winner(board, "X"):
            display(board)
            print("Player X wins!")
            break

    else:
        move = computer_move(board)
        board[move] = "O"

        print("Computer selected:", move + 1)

        if winner(board, "O"):
            display(board)
            print("Computer wins!")
            break

else:
    display(board)
    print("Draw!")
