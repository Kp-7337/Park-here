"""
Unit and functional tests for core Parking operations.
Tests:
- Parking slot management (Add, Find, Update, Delete)
- Vehicle registration and slot allocation
- Duplicate vehicle plate prevention
- Duplicate slot occupancy prevention
- Parking fee calculation based on duration
- Vehicle exit, slot release, and receipt generation
- Automatic slot reassignment from Waiting and Priority Queues
- Overall system KPI analytics
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from data.sample_data import (
    parking_slots,
    initial_active_parked,
    initial_completed_history,
    initial_waiting_queue
)
from structure.linked_list import ActiveParkingLinkedList
from structure.queue import VehicleQueue
from structure.priority_queue import PriorityVehicleQueue
from structure.stack import ParkingOperationStack
from structure.binary_search_tree import BinarySearchTree
from parking.parking_functions import (
    display_slots,
    find_slot_by_id,
    add_parking_slot,
    update_parking_slot,
    delete_parking_slot,
    get_available_slots,
    get_occupied_slots,
    calculate_parking_fee,
    allocate_slot,
    release_slot,
    display_parking_ticket,
    display_exit_bill,
    get_system_summary
)


def run_tests():
    print("=" * 70)
    print("      TESTING PARKING OPERATIONS, ALLOCATIONS & BILLING")
    print("=" * 70)

    # Make working copies of data
    slots = [s.copy() for s in parking_slots]
    history = [h.copy() for h in initial_completed_history]

    ll = ActiveParkingLinkedList()
    bst = BinarySearchTree()
    wq = VehicleQueue()
    pq = PriorityVehicleQueue()
    op_stack = ParkingOperationStack()

    for rec in initial_active_parked:
        ll.add_record(rec)
        bst.insert(rec["parking_id"], rec)

    for w in initial_waiting_queue:
        wq.enqueue(w.copy())

    # 1. Test finding slot
    print("\n1. Finding Slot 'A-01':")
    s_a1 = find_slot_by_id(slots, "A-01")
    assert s_a1 is not None, "Slot A-01 must exist"
    assert s_a1["hourly_rate"] == 20.0
    print(f"   Found Slot A-01: {s_a1['zone']} | Rate: Rs. {s_a1['hourly_rate']}/hr")

    # 2. Test adding new slot with validation
    print("\n2. Adding New Slot ('D-05') to Zone D:")
    new_s = add_parking_slot(slots, "D-05", "Zone D", "Electric Vehicle", 80.0)
    assert new_s is not None, "Slot D-05 must be created"
    assert find_slot_by_id(slots, "D-05") is not None
    print(f"   Successfully added slot: {new_s['slot_id']}")

    # Validation rejection on duplicate slot
    print("\n3. Testing Duplicate Slot Addition Rejection:")
    dup_s = add_parking_slot(slots, "D-05", "Zone D", "Electric Vehicle", 80.0)
    assert dup_s is None, "Duplicate slot addition must be rejected"

    # Validation rejection on negative rate
    invalid_rate = add_parking_slot(slots, "X-99", "Zone X", "Sedan", -50.0)
    assert invalid_rate is None, "Negative hourly rate must be rejected"

    # 4. Test updating slot
    print("\n4. Updating Slot 'D-05' Hourly Rate to Rs. 90.00:")
    updated_s = update_parking_slot(slots, "D-05", hourly_rate=90.0)
    assert updated_s is not None and updated_s["hourly_rate"] == 90.0
    print(f"   Updated hourly rate: Rs. {updated_s['hourly_rate']}/hr")

    # 5. Test deleting slot
    print("\n5. Deleting Unoccupied Slot 'D-05':")
    del_ok = delete_parking_slot(slots, "D-05")
    assert del_ok is True, "Slot should be deleted"
    assert find_slot_by_id(slots, "D-05") is None

    # Cannot delete occupied slot
    del_occupied = delete_parking_slot(slots, "A-01")
    assert del_occupied is False, "Occupied slot deletion must be rejected"
    print("   Protected occupied slot from deletion.")

    # 6. Test Fee Calculation
    print("\n6. Testing Parking Fee Calculation:")
    t_in = "2026-11-18 09:00:00"
    t_out = "2026-11-18 11:30:00"  # 2.5 hours
    hrs, fee = calculate_parking_fee(t_in, t_out, hourly_rate=40.0)
    assert hrs == 2.5, f"Expected 2.5 hours, got {hrs}"
    assert fee == 100.0, f"Expected Rs. 100.0, got {fee}"
    print(f"   2.5 hrs at Rs. 40.00/hr = Rs. {fee:.2f}")

    # 7. Test Parking Allocation
    print("\n7. Allocating Slot to New Arriving Vehicle:")
    veh_test = {
        "vehicle_number": "GJ-01-NEW-9999",
        "customer_name": "Test Driver",
        "phone": "9988776655",
        "vehicle_type": "Sedan",
        "priority": 3
    }
    rec, msg = allocate_slot(slots, veh_test, ll, bst, history, wq, pq)
    assert rec is not None, "Vehicle should be successfully allocated"
    assert rec["vehicle_number"] == "GJ-01-NEW-9999"
    assert rec["slot_id"] == "B-05", f"Expected Slot B-05, got {rec['slot_id']}"
    print(f"   Parked in Slot: {rec['slot_id']} with ID #{rec['parking_id']}")

    # 8. Test Duplicate Vehicle Prevention
    print("\n8. Testing Duplicate Vehicle Allocation Prevention:")
    rec_dup, msg_dup = allocate_slot(slots, veh_test, ll, bst, history, wq, pq)
    assert rec_dup is None, "Duplicate vehicle entry must be rejected"
    print(f"   Duplicate rejected: {msg_dup}")

    # 9. Test Vehicle Exit, Billing and Auto-Reassignment
    print("\n9. Testing Vehicle Exit and Automatic Waiting Queue Reassignment:")
    # First, let's put an emergency vehicle in the priority queue
    em_veh = {
        "vehicle_number": "GJ-01-EMERGENCY-01",
        "customer_name": "Rapid Paramedic",
        "phone": "9825000999",
        "vehicle_type": "Sedan",
        "priority": 1
    }
    pq.enqueue(em_veh, priority=1)
    assert pq.size() == 1

    # Now release slot B-05 (which we just allocated to GJ-01-NEW-9999)
    bill, exit_msg = release_slot(
        slots, rec["parking_id"], ll, bst, history, wq, pq, op_stack
    )
    assert bill is not None, "Exit bill must be generated"
    assert bill["vehicle_number"] == "GJ-01-NEW-9999"
    print(f"   Exit processed: Total Fee Rs. {bill['total_fee']:.2f}")

    # Verify that Slot B-05 was immediately auto-assigned to the emergency vehicle!
    reassigned = ll.search_by_slot_id("B-05")
    assert reassigned is not None, "Slot B-05 should have been auto-reassigned"
    assert reassigned["vehicle_number"] == "GJ-01-EMERGENCY-01", "Should be assigned to priority vehicle"
    assert pq.is_empty() is True, "Priority queue should now be empty"
    print(f"   Auto-reassignment confirmed: Slot B-05 now occupied by {reassigned['vehicle_number']}!")

    # 10. Test System Summary KPIs
    print("\n10. Testing Operational Summary & KPIs:")
    summary = get_system_summary(slots, ll, history, wq, pq)
    print("   Total Slots     :", summary["total_slots"])
    print("   Occupied Slots  :", summary["occupied_slots"])
    print("   Available Slots :", summary["available_slots"])
    print("   Waiting Vehicles:", summary["total_waiting"])
    print("   Total Revenue   : Rs.", summary["total_revenue"])
    assert summary["total_slots"] == len(slots)
    assert summary["occupied_slots"] + summary["available_slots"] == summary["total_slots"]
    assert summary["total_revenue"] > 0

    print("\n" + "=" * 70)
    print("     ALL PARKING OPERATIONS TESTS PASSED SUCCESSFULLY! (10/10)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
