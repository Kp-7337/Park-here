"""
Unit and functional tests for ActiveParkingLinkedList (Singly Linked List).
Tests record insertion, display, search by parking ID, vehicle plate, and slot ID, and node deletion.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from structure.linked_list import ActiveParkingLinkedList
from data.sample_data import initial_active_parked


def run_tests():
    print("=" * 70)
    print("       TESTING ACTIVE PARKING LINKED LIST (SINGLY LINKED LIST)")
    print("=" * 70)

    # 1. Initialize linked list
    ll = ActiveParkingLinkedList()
    assert ll.is_empty() is True, "Linked list must be empty initially"
    assert ll.count() == 0, "Node count must be 0"

    # 2. Add records from sample data
    print("\n1. Populating 4 active parking records into the linked list:")
    for rec in initial_active_parked[:4]:
        ll.add_record(rec)
        print(f"   Added: ID #{rec['parking_id']} - {rec['vehicle_number']} (Slot {rec['slot_id']})")

    assert ll.count() == 4, "Count must be 4"
    assert ll.is_empty() is False, "Linked list should not be empty"

    # 3. Display linked list
    print("\n2. Displaying all records:")
    ll.display_records()

    # 4. Search by Parking ID
    print("\n3. Searching for record by Parking ID (1003):")
    found_id = ll.search_by_parking_id(1003)
    assert found_id is not None, "Parking ID 1003 should be found"
    assert found_id["customer_name"] == "Aarav Sharma"
    print(f"   Found record: {found_id['vehicle_number']} driven by {found_id['customer_name']}")

    # 5. Search by Vehicle License Plate
    print("\n4. Searching for record by Vehicle Plate ('MH-02-CD-5678'):")
    found_plate = ll.search_by_vehicle_number("mh-02-cd-5678")  # Case insensitive test
    assert found_plate is not None, "License plate should be found regardless of case"
    assert found_plate["parking_id"] == 1004
    print(f"   Found record: Slot {found_plate['slot_id']} - ID #{found_plate['parking_id']}")

    # 6. Search by Slot ID
    print("\n5. Searching for record by Slot ID ('A-01'):")
    found_slot = ll.search_by_slot_id("A-01")
    assert found_slot is not None, "Slot A-01 should be found"
    assert found_slot["parking_id"] == 1001

    # 7. Search for non-existent record
    print("\n6. Searching for non-existent record (9999):")
    assert ll.search_by_parking_id(9999) is None, "Non-existent ID must return None"
    assert ll.search_by_vehicle_number("XX-99-ZZ-0000") is None

    # 8. Delete middle node (1002)
    print("\n7. Deleting middle node (Parking ID 1002):")
    del_res = ll.delete_record(1002)
    assert del_res is True, "Deletion must return True"
    assert ll.count() == 3, "Count should reduce to 3"
    assert ll.search_by_parking_id(1002) is None, "Deleted record must not be found"

    # 9. Delete head node (1001)
    print("\n8. Deleting head node (Parking ID 1001):")
    del_head = ll.delete_record(1001)
    assert del_head is True, "Head deletion must succeed"
    assert ll.count() == 2, "Count should reduce to 2"
    assert ll.head.record["parking_id"] == 1003, "New head must be 1003"

    # 10. Verify remaining records
    print("\n9. Verifying remaining items list conversion:")
    all_recs = ll.get_all_records()
    assert len(all_recs) == 2, "Remaining records count must be 2"
    print("   Remaining records count:", len(all_recs))

    print("\n" + "=" * 70)
    print("     ALL ACTIVE PARKING LINKED LIST TESTS PASSED! (10/10)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
