
# Program 1: 8 Puzzle using Depth First Search (DFS)

def get_neighbors(state):
    neighbors = []
    pos = state.index(0)
    row = pos // 3
    col = pos % 3

    moves = [
        (-1, 0), (1, 0), (0, -1), (0, 1)
    ]

    for dr, dc in moves:
        r = row + dr
        c = col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)

            new_state[pos], new_state[new_pos] = (
                new_state[new_pos], new_state[pos]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def dfs(start, goal):
    stack = [start]
    visited = {start}
    parent = {start: None}

    while stack and len(visited) <= 100000:
        current = stack.pop()

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return None


def display(state):
    for i in range(0, 9, 3):
        print(state[i], state[i+1], state[i+2])
    print()


def main():
    start = tuple(map(int, input(
        "Enter initial state (9 digits, use 0 for blank): "
    )))

    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    if len(start) != 9 or set(start) != set(range(9)):
        print("Invalid puzzle state.")
        return

    inversions = 0
    numbers = [x for x in start if x != 0]

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    if inversions % 2 != 0:
        print("Solution is not possible.")
        return

    print("\nInitial State:")
    display(start)

    path = dfs(start, goal)

    if path:
        print("Solution found using DFS!")
        print("Number of moves:", len(path) - 1)

        for state in path:
            display(state)
    else:
        print("Solution not found within the search limit.")


if __name__ == "__main__":
    main()
