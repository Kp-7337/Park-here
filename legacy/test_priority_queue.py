"""
Unit and functional tests for PriorityVehicleQueue.
Tests priority ordering: Emergency (Rank 1) > VIP/Staff (Rank 2) > Standard (Rank 3).
Verifies that higher priority vehicles bypass normal vehicles regardless of arrival order.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from structure.priority_queue import PriorityVehicleQueue


def run_tests():
    print("=" * 70)
    print("      TESTING PRIORITY VEHICLE QUEUE (EMERGENCY & VIP RANKING)")
    print("=" * 70)

    pq = PriorityVehicleQueue()
    assert pq.is_empty() is True, "Priority queue must be initially empty"
    assert pq.size() == 0, "Initial size must be 0"

    print("\n1. Enqueueing vehicles in random priority order:")
    v_std1 = {"vehicle_number": "GJ-01-STD-111", "customer_name": "Standard Driver 1", "vehicle_type": "Sedan"}
    v_vip = {"vehicle_number": "GJ-01-VIP-777", "customer_name": "VIP Dignitary", "vehicle_type": "Sedan"}
    v_std2 = {"vehicle_number": "GJ-01-STD-222", "customer_name": "Standard Driver 2", "vehicle_type": "SUV"}
    v_emer = {"vehicle_number": "GJ-01-AMB-108", "customer_name": "Emergency Ambulance", "vehicle_type": "Electric Vehicle"}

    # Enqueue Standard first
    pq.enqueue(v_std1, priority=3)
    print("   Enqueued: Standard Driver 1 (Rank 3)")

    # Enqueue VIP second
    pq.enqueue(v_vip, priority=2)
    print("   Enqueued: VIP Dignitary (Rank 2)")

    # Enqueue Standard third
    pq.enqueue(v_std2, priority=3)
    print("   Enqueued: Standard Driver 2 (Rank 3)")

    # Enqueue Emergency last
    pq.enqueue(v_emer, priority=1)
    print("   Enqueued: Emergency Ambulance (Rank 1) [Arrived LAST]")

    assert pq.size() == 4, "Total items should be 4"

    # 2. Display Queue
    print("\n2. Displaying Priority Queue contents:")
    pq.display()

    # 3. Peek top element
    print("\n3. Peeking top priority vehicle without removing:")
    top_veh = pq.peek()
    print("   Top vehicle:", top_veh["vehicle_number"], f"({top_veh['customer_name']})")
    assert top_veh["vehicle_number"] == "GJ-01-AMB-108", "Emergency Ambulance must be at front of queue"
    assert pq.size() == 4, "Peek must not alter queue size"

    # 4. Dequeue in order of priority
    print("\n4. Dequeuing all vehicles and verifying priority processing:")
    d1 = pq.dequeue()
    print(f"   1st Served: {d1['vehicle_number']} - {d1['customer_name']}")
    assert d1["vehicle_number"] == "GJ-01-AMB-108", "1st served must be Emergency Ambulance (Rank 1)"

    d2 = pq.dequeue()
    print(f"   2nd Served: {d2['vehicle_number']} - {d2['customer_name']}")
    assert d2["vehicle_number"] == "GJ-01-VIP-777", "2nd served must be VIP (Rank 2)"

    d3 = pq.dequeue()
    print(f"   3rd Served: {d3['vehicle_number']} - {d3['customer_name']}")
    assert d3["vehicle_number"] == "GJ-01-STD-111", "3rd served must be Standard 1 (FIFO among rank 3)"

    d4 = pq.dequeue()
    print(f"   4th Served: {d4['vehicle_number']} - {d4['customer_name']}")
    assert d4["vehicle_number"] == "GJ-01-STD-222", "4th served must be Standard 2"

    assert pq.is_empty() is True, "Priority queue should now be empty"

    # 5. Empty dequeue safety
    print("\n5. Testing empty queue safety:")
    empty_res = pq.dequeue()
    assert empty_res is None, "Dequeuing empty queue must return None"

    print("\n" + "=" * 70)
    print("     ALL PRIORITY VEHICLE QUEUE TESTS PASSED SUCCESSFULLY! (6/6)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
