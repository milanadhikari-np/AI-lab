graph = {
    'A': {'B': 6, 'D': 6},
    'B': {'A': 6, 'C': 5, 'E': 10},
    'C': {'B': 5, 'D': 6, 'F': 7},
    'D': {'A': 6, 'C': 6, 'H': 4},
    'E': {'B': 10, 'F': 6},
    'F': {'C': 7, 'E': 6, 'H': 6},
    'H': {'D': 4, 'F': 6, 'G': 3},
    'G': {'H': 3}
}

h = {'A': 12, 'B': 19, 'C': 13, 'D': 6,
     'E': 6, 'F': 4, 'H': 3, 'G': 0}


def astar(start, goal):
    open_list = [start]
    closed_list = []
    g = {start: 0}
    parent = {}

    while open_list:
        n = min(open_list, key=lambda x: g[x] + h[x])
 
        if n == goal:
            path = []
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            print("Path:", path[::-1])
            print("Cost:", g[goal])
            return

        open_list.remove(n)
        closed_list.append(n)

        for w, cost in graph[n].items():
            new_cost = g[n] + cost

            if w not in g or new_cost < g[w]:
                g[w] = new_cost
                parent[w] = n

                if w in closed_list:
                    closed_list.remove(w)

                if w not in open_list:
                    open_list.append(w)

    print("Path not found")


start = input("Enter start node: ").strip().upper()

while start not in graph:
    print("Invalid node. Choose from A to H.")
    start = input("Enter start node: ").strip().upper()

astar(start, 'G')
