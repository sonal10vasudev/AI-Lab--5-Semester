
# Week 3 - A* Search Algorithm

def a_star(graph, heuristic, start, goal):

    open_list = [start]
    closed_list = []

    g = {start: 0}
    parent = {start: None}

    while open_list:

        current = min(
            open_list,
            key=lambda node: g[node] + heuristic[node]
        )

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path, g[goal]

        open_list.remove(current)
        closed_list.append(current)

        for neighbor, cost in graph[current]:

            new_cost = g[current] + cost

            if neighbor not in g or new_cost < g[neighbor]:

                g[neighbor] = new_cost
                parent[neighbor] = current

                if neighbor in closed_list:
                    closed_list.remove(neighbor)

                if neighbor not in open_list:
                    open_list.append(neighbor)

    return None, None


def main():

    n = int(input("Enter number of nodes: "))
    e = int(input("Enter number of edges: "))

    graph = {i: [] for i in range(n)}

    print("Enter edges (source destination cost):")

    for i in range(e):
        u, v, cost = map(int, input().split())
        graph[u].append((v, cost))
        graph[v].append((u, cost))

    heuristic = {}

    print("Enter heuristic values for each node:")

    for i in range(n):
        heuristic[i] = int(input("Heuristic of node " + str(i) + ": "))

    start = int(input("Enter start node: "))
    goal = int(input("Enter goal node: "))

    if start not in graph or goal not in graph:
        print("Invalid start or goal node.")
        return

    path, cost = a_star(graph, heuristic, start, goal)

    if path:
        print("\nPath found:")
        print(" -> ".join(map(str, path)))
        print("Total path cost:", cost)
    else:
        print("No path found.")


if __name__ == "__main__":
    main()
