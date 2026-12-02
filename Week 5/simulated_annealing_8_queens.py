
# Week 5 - Simulated Annealing for 8-Queens Problem

import random
import math


def calculate_heuristic(board):
    conflicts = 0

    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j]:
                conflicts += 1

            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def simulated_annealing():

    board = [random.randint(0, 7) for i in range(8)]

    temperature = 100
    cooling_rate = 0.99

    while temperature > 0.01:

        current_h = calculate_heuristic(board)

        if current_h == 0:
            return board

        new_board = board[:]

        col = random.randint(0, 7)
        row = random.randint(0, 7)

        new_board[col] = row

        new_h = calculate_heuristic(new_board)

        difference = new_h - current_h

        if difference < 0:
            board = new_board

        else:
            probability = math.exp(-difference / temperature)

            if random.random() < probability:
                board = new_board

        temperature *= cooling_rate

    if calculate_heuristic(board) == 0:
        return board

    return None


def display_board(board):

    for row in range(8):
        for col in range(8):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def main():

    solution = None

    for attempt in range(1000):
        solution = simulated_annealing()

        if solution is not None:
            break

    if solution is not None:
        print("Solution found!")
        print("Queen positions:", solution)

        print("\nChessboard:")
        display_board(solution)

        print("\nHeuristic value:",
              calculate_heuristic(solution))
    else:
        print("Solution not found. Try again.")


if __name__ == "__main__":
    main()
