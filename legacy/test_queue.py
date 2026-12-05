"""
Unit and functional tests for VehicleQueue (FIFO - First-In, First-Out).
Tests arrival order preservation, enqueue, dequeue, peek, size, empty queue safety, and plate-based removal.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from structure.queue import VehicleQueue
from data.sample_data import initial_waiting_queue


def run_tests():
    print("=" * 70)
    print("         TESTING WAITING VEHICLE QUEUE (FIFO ARRIVAL ORDER)")
    print("=" * 70)

    # 1. Initialize queue
    q = VehicleQueue()
    assert q.is_empty() is True, "New queue must be empty"
    assert q.size() == 0, "Initial size must be 0"

    # 2. Empty safety
    print("\n1. Testing safety on empty queue dequeue & peek:")
    assert q.dequeue() is None, "Dequeue on empty queue must return None"
    assert q.peek() is None, "Peek on empty queue must return None"

    # 3. Enqueue vehicles in arrival order
    print("\n2. Enqueueing 3 vehicles in order of arrival:")
    v1 = {"vehicle_number": "GJ-01-WQ-101", "customer_name": "Driver 1", "vehicle_type": "Sedan"}
    v2 = {"vehicle_number": "GJ-01-WQ-102", "customer_name": "Driver 2", "vehicle_type": "SUV"}
    v3 = {"vehicle_number": "GJ-01-WQ-103", "customer_name": "Driver 3", "vehicle_type": "Two-Wheeler"}

    q.enqueue(v1)
    q.enqueue(v2)
    q.enqueue(v3)

    assert q.size() == 3, "Queue size must be 3"
    assert q.is_empty() is False, "Queue should not be empty"

    # 4. Display queue
    print("\n3. Displaying Waiting Queue contents:")
    q.display()

    # 5. Peek front vehicle
    print("\n4. Peeking at Front Vehicle without removing:")
    front = q.peek()
    print("   Front Vehicle:", front["vehicle_number"], f"({front['customer_name']})")
    assert front["vehicle_number"] == "GJ-01-WQ-101", "Front must be v1"
    assert q.size() == 3, "Peek must not change queue size"

    # 6. Dequeue vehicles in strict FIFO order
    print("\n5. Dequeuing vehicles in FIFO arrival sequence:")
    d1 = q.dequeue()
    print(f"   Dequeued #1: {d1['vehicle_number']} (Arrival #1)")
    assert d1["vehicle_number"] == "GJ-01-WQ-101", "First out must be first in"
    assert q.size() == 2

    d2 = q.dequeue()
    print(f"   Dequeued #2: {d2['vehicle_number']} (Arrival #2)")
    assert d2["vehicle_number"] == "GJ-01-WQ-102"
    assert q.size() == 1

    d3 = q.dequeue()
    print(f"   Dequeued #3: {d3['vehicle_number']} (Arrival #3)")
    assert d3["vehicle_number"] == "GJ-01-WQ-103"
    assert q.is_empty() is True, "Queue must be empty after all items are dequeued"

    # 7. Test cancellation / removal by vehicle number
    print("\n6. Testing vehicle cancellation from waiting queue:")
    q.enqueue({"vehicle_number": "GJ-01-CANCEL-1", "customer_name": "Leaving Driver"})
    q.enqueue({"vehicle_number": "GJ-01-STAY-2", "customer_name": "Staying Driver"})
    assert q.size() == 2

    removed = q.remove_by_vehicle("gj-01-cancel-1")
    assert removed is not None, "Vehicle should be found and removed"
    assert removed["vehicle_number"] == "GJ-01-CANCEL-1"
    assert q.size() == 1
    assert q.peek()["vehicle_number"] == "GJ-01-STAY-2"
    print("   Successfully removed leaving vehicle without breaking queue order.")

    print("\n" + "=" * 70)
    print("       ALL WAITING QUEUE TESTS PASSED SUCCESSFULLY! (7/7)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
