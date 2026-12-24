# Graph represented using Adjacency List
graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'E'],
    'C': ['B', 'D', 'F'],
    'D': ['A', 'C', 'H'],
    'E': ['B', 'F'],
    'F': ['C', 'E', 'H'],
    'H': ['D', 'F', 'G'],
    'G': ['H']
}

# ----------------- BREADTH FIRST SEARCH -----------------

visited = []
queue = []

def bfs(visited, graph, node, goal_node):
    print("\n========== BREADTH FIRST SEARCH (BFS) ==========")
    print(f"Starting Node: {node}")
    print(f"Goal Node: {goal_node}")
    print("\nTraversal Output:")

    visited.append(node)
    queue.append(node)

    while queue:
        current_node = queue.pop(0)
        print(current_node)

        if current_node == goal_node:
            print(f"Goal node found: {goal_node}")
            return

        for child in graph[current_node]:
            if child not in visited:
                visited.append(child)
                queue.append(child)

# BFS Input
start_node = input("Enter start node for BFS: ").strip().upper()
goal_node = input("Enter goal node (default G): ").strip().upper()

if goal_node == "":
    goal_node = 'G'

# FIX: stop wrong input from crashing the program
while start_node not in graph or goal_node not in graph:
    print("Invalid node. Choose from A to H.")
    start_node = input("Enter start node for BFS: ").strip().upper()
    goal_node = input("Enter goal node (default G): ").strip().upper() or 'G'

bfs(visited, graph, start_node, goal_node)


# ----------------- DEPTH FIRST SEARCH -----------------

visited = set()

def dfs(visited, graph, node, goal_node):
    if node not in visited:
        print(node)
        visited.add(node)

        if node == goal_node:
            print(f"Goal node found: {goal_node}")
            return True

        for child in graph[node]:
            if dfs(visited, graph, child, goal_node):
                return True

    return False

# DFS Input
start_node = input("\nEnter start node for DFS: ").strip().upper()
goal_node = input("Enter goal node (default G): ").strip().upper()

if goal_node == "":
    goal_node = 'G'

# FIX: same check for DFS
while start_node not in graph or goal_node not in graph:
    print("Invalid node. Choose from A to H.")
    start_node = input("Enter start node for DFS: ").strip().upper()
    goal_node = input("Enter goal node (default G): ").strip().upper() or 'G'

print("\n========== DEPTH FIRST SEARCH (DFS) ==========")
print(f"Starting Node: {start_node}")
print(f"Goal Node: {goal_node}")
print("\nTraversal Output:")

dfs(visited, graph, start_node, goal_node)