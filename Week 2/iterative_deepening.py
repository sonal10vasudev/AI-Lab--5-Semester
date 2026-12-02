
# Program 2: Iterative Deepening Search (IDS)

def depth_limited_search(graph, node, goal, limit, path):

    if node == goal:
        return path

    if limit == 0:
        return None

    for neighbor in graph[node]:
        if neighbor not in path:
            result = depth_limited_search(
                graph, neighbor, goal, limit - 1, path + [neighbor]
            )

            if result:
                return result

    return None


def iterative_deepening(graph, start, goal, max_depth):

    for depth in range(max_depth + 1):
        print("Searching at depth:", depth)

        result = depth_limited_search(
            graph, start, goal, depth, [start]
        )

        if result:
            return result

    return None


def main():

    n = int(input("Enter number of nodes: "))
    e = int(input("Enter number of edges: "))

    graph = {i: [] for i in range(n)}

    print("Enter edges (u v):")

    for i in range(e):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)

    start = int(input("Enter start node: "))
    goal = int(input("Enter goal node: "))
    max_depth = int(input("Enter maximum depth: "))

    if (start not in graph or goal not in graph
            or max_depth < 0):
        print("Invalid input.")
        return

    result = iterative_deepening(
        graph, start, goal, max_depth
    )

    if result:
        print("Goal found!")
        print("Path:", " -> ".join(map(str, result)))
    else:
        print("Goal not found within maximum depth.")


if __name__ == "__main__":
    main()

