# Program 1: Tic-Tac-Toe Game

def display(board):
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")


def check_winner(board, p):
    win = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a,b,c in win:
        if board[a] == board[b] == board[c] == p:
            return True
    return False


def main():
    board = [" "] * 9
    player = "X"

    while True:
        display(board)

        try:
            pos = int(input("Player " + player + ", enter position (1-9): "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if pos < 1 or pos > 9 or board[pos-1] != " ":
            print("Invalid position.")
            continue

        board[pos-1] = player

        if check_winner(board, player):
            display(board)
            print("Player", player, "wins!")
            break

        if " " not in board:
            display(board)
            print("Match Draw!")
            break

        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    main()