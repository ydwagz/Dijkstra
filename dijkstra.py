graph = {
    'A': {'B': 5, 'C': 2},
    'B': {'A': 5, 'C': 1, 'D': 4, 'E': 2},
    'C': {'A': 2, 'B': 1, 'E': 7},
    'D': {'B': 4, 'E': 6, 'F': 3},
    'E': {'B': 2, 'C': 7, 'D': 6, 'F': 1},
    'F': {'D': 3, 'E': 1}
}

def dijkstra(graph, start, end):
    distances = {}
    previous = {}
    for node in graph:
        distances[node] = float('inf')
        previous[node] = None
    distances[start] = 0

    unvisited = list(graph)

    while unvisited:
        current = unvisited[0]
        for node in unvisited:
            if distances[node] < distances[current]:
                current = node

        unvisited.remove(current)

        if current == end:
            break

        for neighbor, weight in graph[current].items():
            new_distance = distances[current] + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current 

    path = []
    node = end
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()

    return path, distances[end]

print(dijkstra(graph, 'A', 'F'))
print(dijkstra(graph, 'D', 'E')) 

