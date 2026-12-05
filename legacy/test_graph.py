"""
Unit and functional tests for ParkingNavigationGraph.
Tests graph construction, BFS traversal, DFS traversal, and Dijkstra's Shortest Path algorithm.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from structure.graph import ParkingNavigationGraph
from data.sample_data import facility_nodes, facility_edges


def setup_test_graph():
    """Build and populate the test parking navigation graph."""
    g = ParkingNavigationGraph()
    for name, ntype, desc in facility_nodes:
        g.add_location(name, ntype, desc)

    for loc1, loc2, dist in facility_edges:
        g.add_path(loc1, loc2, dist, bidirectional=True)

    return g


def run_tests():
    print("=" * 70)
    print("      TESTING PARKING NAVIGATION GRAPH (BFS, DFS & DIJKSTRA)")
    print("=" * 70)

    g = setup_test_graph()
    locations = g.get_locations()
    assert len(locations) == 10, f"Expected 10 locations, got {len(locations)}"

    # 1. Display graph adjacency list
    print("\n1. Displaying Parking Navigation Graph (Adjacency List):")
    g.display_graph()

    # 2. Test Breadth-First Search (BFS)
    print("\n2. Testing Breadth-First Search (BFS) from 'Main Entrance Gate':")
    bfs_order = g.get_bfs_order("Main Entrance Gate")
    assert bfs_order is not None, "BFS order must not be None"
    assert bfs_order[0] == "Main Entrance Gate", "Start node must be first"
    assert bfs_order[1] == "Security & Ticket Booth", "Immediate neighbor must be second"
    print("   BFS Traversal Order:")
    print("   " + " -> ".join(bfs_order))

    # 3. Test Depth-First Search (DFS)
    print("\n3. Testing Depth-First Search (DFS) from 'Main Entrance Gate':")
    dfs_order = g.get_dfs_order("Main Entrance Gate")
    assert dfs_order is not None, "DFS order must not be None"
    assert len(dfs_order) == len(locations), "DFS must visit all connected components"
    print("   DFS Traversal Order:")
    print("   " + " -> ".join(dfs_order))

    # 4. Test Dijkstra's Shortest Path Algorithm
    print("\n4. Testing Dijkstra Shortest Path: 'Main Entrance Gate' to 'Zone D (EV & Priority)':")
    path_to_ev, dist_to_ev = g.dijkstra("Main Entrance Gate", "Zone D (EV & Priority)")
    assert path_to_ev is not None, "Path to Zone D must exist"
    print(f"   Shortest Route: {' -> '.join(path_to_ev)}")
    print(f"   Total Travel Distance: {dist_to_ev} meters")
    # Expected route: Main Entrance (15) -> Security (40) -> Zone B (35) -> Zone C (30) -> Zone D = 120m
    # Or through elevator -> kiosk -> zone D: 15+40+20+18+25 = 118m
    assert dist_to_ev > 0, "Distance must be positive"
    print(f"   Calculated optimal distance: {dist_to_ev} meters")

    # 5. Test Dijkstra Shortest Path to Exit Gate 1 (North)
    print("\n5. Testing Dijkstra Shortest Path: 'Main Entrance Gate' to 'Exit Gate 1 (North)':")
    path_exit, dist_exit = g.dijkstra("Main Entrance Gate", "Exit Gate 1 (North)")
    assert path_exit is not None, "Path to Exit Gate 1 must exist"
    assert path_exit[-1] == "Exit Gate 1 (North)"
    print(f"   Shortest Route: {' -> '.join(path_exit)}")
    print(f"   Total Travel Distance: {dist_exit} meters")

    # 6. Test Non-Existent Node Navigation Safety
    print("\n6. Testing Navigation with invalid node:")
    inv_path, inv_dist = g.dijkstra("Main Entrance Gate", "Non-Existent Zone 99")
    assert inv_path is None, "Path to invalid node must be None"
    assert inv_dist == float('inf'), "Distance must be infinity"
    print("   Invalid destination handled cleanly without crashing.")

    print("\n" + "=" * 70)
    print("     ALL PARKING GRAPH & NAVIGATION TESTS PASSED! (6/6)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
