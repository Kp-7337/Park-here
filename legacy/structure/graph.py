"""
ParkingNavigationGraph Implementation (Weighted Adjacency List Graph).
Represents interconnected parking zones, entry gates, exit gates, EV stations, elevators, and payment kiosks.
Supports:
  - Breadth-First Search (BFS) Traversal
  - Depth-First Search (DFS) Traversal
  - Dijkstra's Algorithm for Shortest Path Navigation with Distance Calculation
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from collections import deque


class ParkingNavigationGraph:
    def __init__(self):
        """Initialize an empty parking navigation graph."""
        # Adjacency list: {location: [(neighbor, distance_meters), ...]}
        self.graph = {}
        # Metadata dictionary: {location: {"type": ..., "description": ...}}
        self.node_meta = {}

    def add_location(self, location_name, loc_type="Zone", description=""):
        """
        Add a parking zone, gate, or facility location node to the graph.
        :param location_name: String unique name of the location.
        :param loc_type: Type category ('Entrance', 'Exit', 'Zone', 'Facility', 'Kiosk').
        :param description: Descriptive text about this location.
        """
        if location_name not in self.graph:
            self.graph[location_name] = []
            self.node_meta[location_name] = {
                "type": loc_type,
                "description": description
            }

    def add_path(self, loc1, loc2, distance_meters=20, bidirectional=True):
        """
        Add a weighted edge (driveway / walking path) between two locations.
        :param loc1: Name of first location.
        :param loc2: Name of second location.
        :param distance_meters: Distance in meters between the locations.
        :param bidirectional: Whether traffic flows both directions (default True).
        """
        if loc1 not in self.graph:
            self.add_location(loc1)
        if loc2 not in self.graph:
            self.add_location(loc2)

        # Check if edge already exists loc1 -> loc2
        existing1 = [dest for dest, dist in self.graph[loc1]]
        if loc2 not in existing1:
            self.graph[loc1].append((loc2, distance_meters))

        if bidirectional:
            existing2 = [dest for dest, dist in self.graph[loc2]]
            if loc1 not in existing2:
                self.graph[loc2].append((loc1, distance_meters))

    def get_locations(self):
        """Return list of all location names in the graph."""
        return list(self.graph.keys())

    def get_neighbors(self, location):
        """Return list of (neighbor_name, distance_meters) tuples for a location."""
        return self.graph.get(location, [])

    def display_graph(self):
        """Display the complete adjacency list representing the parking network."""
        print("\nParking Navigation Network (Adjacency List with Distances):")
        for loc, edges in self.graph.items():
            meta = self.node_meta.get(loc, {})
            ltype = meta.get("type", "Zone")
            if edges:
                conn_strs = [f"{dest} ({dist}m)" for dest, dist in edges]
                print(f"  [{ltype}] {loc}  --->  {', '.join(conn_strs)}")
            else:
                print(f"  [{ltype}] {loc}  --->  (Isolated)")

    def get_bfs_order(self, start_location):
        """
        Perform Breadth-First Search (BFS) starting from start_location.
        Explores immediate neighboring parking zones layer by layer using a FIFO queue.
        :param start_location: String name of the start node.
        :return: List of visited locations in BFS order, or None if start not in graph.
        """
        if start_location not in self.graph:
            return None

        visited = set()
        queue = deque([start_location])
        traversal_order = []

        while queue:
            current = queue.popleft()
            if current not in visited:
                traversal_order.append(current)
                visited.add(current)

                for neighbor, _ in self.graph.get(current, []):
                    if neighbor not in visited:
                        queue.append(neighbor)

        return traversal_order

    def bfs(self, start_location):
        """Print BFS traversal results."""
        order = self.get_bfs_order(start_location)
        if order is None:
            print(f"Location '{start_location}' not found in parking network.")
            return

        print(f"\nBFS Layer-by-Layer Traversal starting from '{start_location}':")
        print("  " + "  -->  ".join(order))

    def get_dfs_order(self, start_location):
        """
        Perform Depth-First Search (DFS) starting from start_location.
        Explores as far as possible along each branch before backtracking.
        :param start_location: String name of start node.
        :return: List of visited locations in DFS order, or None if start not in graph.
        """
        if start_location not in self.graph:
            return None

        visited = set()
        traversal_order = []
        self._dfs_recursive(start_location, visited, traversal_order)
        return traversal_order

    def _dfs_recursive(self, current, visited, traversal_order):
        visited.add(current)
        traversal_order.append(current)

        for neighbor, _ in self.graph.get(current, []):
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, traversal_order)

    def dfs(self, start_location):
        """Print DFS traversal results."""
        order = self.get_dfs_order(start_location)
        if order is None:
            print(f"Location '{start_location}' not found in parking network.")
            return

        print(f"\nDFS Deep Route Traversal starting from '{start_location}':")
        print("  " + "  -->  ".join(order))

    def dijkstra(self, start_location, destination):
        """
        Compute the shortest driving/walking path between two parking locations using Dijkstra's algorithm.
        :param start_location: Starting zone or gate.
        :param destination: Target zone, slot area, or exit gate.
        :return: (path_list, total_distance_meters) or (None, infinity) if unreachable.
        """
        if start_location not in self.graph or destination not in self.graph:
            return None, float('inf')

        # Distances dictionary with infinity
        distances = {loc: float('inf') for loc in self.graph}
        distances[start_location] = 0
        predecessors = {loc: None for loc in self.graph}

        # Unvisited nodes set
        unvisited = set(self.graph.keys())

        while unvisited:
            # Find node in unvisited with smallest distance
            current = None
            current_dist = float('inf')
            for node in unvisited:
                if distances[node] < current_dist:
                    current_dist = distances[node]
                    current = node

            if current is None or current_dist == float('inf'):
                break

            if current == destination:
                break

            unvisited.remove(current)

            for neighbor, weight in self.graph.get(current, []):
                if neighbor in unvisited:
                    new_dist = distances[current] + weight
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        predecessors[neighbor] = current

        if distances[destination] == float('inf'):
            return None, float('inf')

        # Reconstruct path from destination backwards
        path = []
        curr = destination
        while curr is not None:
            path.append(curr)
            curr = predecessors[curr]
        path.reverse()

        return path, distances[destination]
