
# Week 4 - Hill Climbing Algorithm for N-Queens

import random


def calculate_heuristic(board, n):
    conflicts = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j]:
                conflicts += 1

            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def hill_climbing(n):
    board = [random.randint(0, n - 1) for i in range(n)]

    while True:
        current_h = calculate_heuristic(board, n)

        if current_h == 0:
            return board

        best_board = board[:]
        best_h = current_h

        for col in range(n):
            for row in range(n):
                if row != board[col]:
                    new_board = board[:]
                    new_board[col] = row

                    h = calculate_heuristic(new_board, n)

                    if h < best_h:
                        best_h = h
                        best_board = new_board

        if best_h >= current_h:
            return None

        board = best_board


def display_board(board, n):
    for row in range(n):
        for col in range(n):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def main():
    n = int(input("Enter number of queens: "))

    if n < 4:
        print("No solution exists for this N using the standard N-Queens problem.")
        return

    solution = None

    for attempt in range(1000):
        solution = hill_climbing(n)

        if solution is not None:
            break

    if solution:
        print("\nSolution found!")
        print("Board positions:", solution)
        print("\nChessboard:")
        display_board(solution, n)
        print("Heuristic value:", calculate_heuristic(solution, n))
    else:
        print("Solution not found. Try again.")


if __name__ == "__main__":
    main()
