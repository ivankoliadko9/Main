import heapq

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('C', 10), ('D', 2)]
}


def dijkstra(graph, start, end):
    distances = {}

    for city in graph:
        distances[city] = float('inf')

    distances[start] = 0

    previous = {}
    queue = [(0, start)]

    while queue:
        current_distance, current_city = heapq.heappop(queue)

        if current_distance > distances[current_city]:
            continue

        if current_city == end:
            break

        for neighbor, weight in graph[current_city]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_city

                heapq.heappush(queue, (new_distance, neighbor))


    if distances[end] == float('inf'):
        return None, float('inf')


    path = []
    city = end

    while city != start:
        path.append(city)
        city = previous[city]

    path.append(start)
    path.reverse()

    return path, distances[end]


start = 'A'
end = 'E'

path, distance = dijkstra(graph, start, end)

print("Маршрут доставки:")

if path is not None:
    print("Найкоротший шлях:", " -> ".join(path))
    print("Загальна відстань:", distance)
else:
    print("Маршрут не знайдено")
