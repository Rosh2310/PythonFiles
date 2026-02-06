from collections import deque

# --------- Queue of Jobs Example ---------
print("=== Processing Jobs ===")

jobs = deque(["Job1", "Job2", "Job3", "Job4"])

while jobs:
    current_job = jobs.popleft()  # FIFO: remove from front
    print(f"Processing {current_job}")

print("\n=== BFS Graph Traversal ===")

# --------- BFS Graph Traversal Example ---------
# Representing a graph as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def bfs(start_node):
    visited = set()             # Track visited nodes
    queue = deque([start_node]) # Initialize queue with start_node

    while queue:
        node = queue.popleft()  # Remove from front
        if node not in visited:
            print(f"Visited {node}")
            visited.add(node)   # Mark as visited
            # Add all unvisited neighbors to queue
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

# Start BFS traversal from node 'A'
bfs('A')
