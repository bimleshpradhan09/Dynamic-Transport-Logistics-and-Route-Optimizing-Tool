import heapq


class Graph:
    def __init__(self):
        # Maps a location to a list of (neighbor, distance) tuples
        self.graph = {}

    def add_route(self, source, destination, distance):
        if source not in self.graph:
            self.graph[source] = []
        if destination not in self.graph:
            self.graph[destination] = []

        # Adding bidirectional routes (undirected graph)
        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))

    def get_graph(self):
        return self.graph


class RouteOptimizer:
    def __init__(self, graph):
        self.graph = graph

    def shortest_path(self, start, end):
        # priority_queue = [(cumulative_cost, current_node, path_list)]
        priority_queue = [(0, start, [])]
        visited = set()

        while priority_queue:
            cost, current, path = heapq.heappop(priority_queue)

            if current in visited:
                continue

            visited.add(current)
            path = path + [current]

            if current == end:
                return cost, path

            # Safely check neighbors
            for neighbor, distance in self.graph.get(current, []):
                if neighbor not in visited:
                    heapq.heappush(
                        priority_queue,
                        (cost + distance, neighbor, path)
                    )

        return float("inf"), []


def get_route_input():
    try:
        num_routes = int(input("Enter number of routes: "))
        route_list = []
        for _ in range(num_routes):
            source = input("Enter source: ")
            destination = input("Enter destination: ")
            distance = int(input("Enter distance: "))
            route_list.append((source, destination, distance))

        start = input("Enter start location: ")
        end = input("Enter destination location: ")
        return route_list, start, end
    except ValueError:
        print("Invalid input. Please enter numbers for distance and count.")
        return [], "", ""


def display_output(distance, path):
    if distance == float("inf"):
        print("\n----- RESULT -----")
        print("No route found between those locations.")
    else:
        print("\n----- OPTIMIZED ROUTE -----")
        print("Best Route:", " -> ".join(path))
        print(f"Minimum Distance: {distance} km")


def main():
    graph_obj = Graph()
    route_list, start, end = get_route_input()

    if not route_list and not start:
        return

    for source, destination, distance in route_list:
        graph_obj.add_route(source, destination, distance)

    optimizer = RouteOptimizer(graph_obj.get_graph())
    distance, path = optimizer.shortest_path(start, end)

    display_output(distance, path)


if __name__ == "__main__":
    main()