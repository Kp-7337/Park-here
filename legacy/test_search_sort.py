"""
Unit and functional tests for Searching and Sorting algorithms.
Tests:
- Linear Search for slots and vehicle records
- Binary Search on sorted slot lists and sorted parking records
- Bubble Sort on parking slots by slot_id and hourly_rate
- Insertion Sort on parking records by duration, vehicle number, and parking ID
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from data.sample_data import parking_slots, initial_active_parked, initial_completed_history
from parking.search_sort import (
    linear_search_slot_by_id,
    linear_search_record_by_vehicle,
    linear_search_record_by_id,
    binary_search_record_by_id,
    binary_search_slot_by_id,
    bubble_sort_slots,
    insertion_sort_records_by_duration,
    insertion_sort_records_by_vehicle_no,
    insertion_sort_records_by_id
)


def run_tests():
    print("=" * 70)
    print("         TESTING SEARCHING & SORTING ALGORITHMS")
    print("=" * 70)

    # 1. Linear Search on Slots
    print("\n1. Testing Linear Search on Parking Slots:")
    slot, steps = linear_search_slot_by_id(parking_slots, "B-03")
    assert slot is not None, "Slot B-03 must be found"
    assert slot["zone"] == "Zone B"
    print(f"   Found Slot 'B-03' in {steps} comparisons. Rate: Rs. {slot['hourly_rate']}/hr")

    missing_slot, m_steps = linear_search_slot_by_id(parking_slots, "Z-99")
    assert missing_slot is None, "Slot Z-99 must not exist"
    print(f"   Search for non-existent slot 'Z-99': Not found after {m_steps} comparisons.")

    # 2. Linear Search on Records by Vehicle Plate
    print("\n2. Testing Linear Search on Records by License Plate:")
    rec, r_steps = linear_search_record_by_vehicle(initial_active_parked, "DL-08-GH-9876")
    assert rec is not None, "Record must be found"
    assert rec["customer_name"] == "Rohan Verma"
    print(f"   Found Vehicle 'DL-08-GH-9876' (Driver: {rec['customer_name']}) in {r_steps} comparisons.")

    # 3. Binary Search on Sorted Parking Records
    print("\n3. Testing Binary Search for Parking ID on Sorted Records:")
    sorted_records = insertion_sort_records_by_id(initial_active_parked, ascending=True)
    target_id = 1007
    found_bin, bin_steps, bin_path = binary_search_record_by_id(sorted_records, target_id)
    assert found_bin is not None, f"Record #{target_id} must be found"
    assert found_bin["parking_id"] == target_id
    print(f"   Binary Search found ID #{target_id} in {bin_steps} comparisons!")
    print(f"   Binary search path checked: {' -> '.join(map(str, bin_path))}")

    # 4. Binary Search on Sorted Slots
    print("\n4. Testing Binary Search on Alphabetically Sorted Slots:")
    sorted_slots = bubble_sort_slots(parking_slots, key="slot_id", ascending=True)
    found_s_bin, s_bin_steps, s_bin_path = binary_search_slot_by_id(sorted_slots, "C-02")
    assert found_s_bin is not None, "Slot C-02 must be found"
    assert found_s_bin["slot_id"] == "C-02"
    print(f"   Binary Search found Slot 'C-02' in {s_bin_steps} comparisons! Path: {' -> '.join(s_bin_path)}")

    # 5. Bubble Sort on Slots by Hourly Rate
    print("\n5. Testing Bubble Sort on Slots by Hourly Rate (Ascending):")
    sorted_by_rate = bubble_sort_slots(parking_slots, key="hourly_rate", ascending=True)
    rates = [s["hourly_rate"] for s in sorted_by_rate]
    print("   Sorted Rates:", rates[:8], "...")
    assert rates == sorted(rates), "Rates must be in ascending order"
    assert sorted_by_rate[0]["hourly_rate"] == 20.0, "Cheapest rate should be 20.0"
    assert sorted_by_rate[-1]["hourly_rate"] == 80.0, "Highest rate should be 80.0"

    # 6. Bubble Sort Descending
    print("\n6. Testing Bubble Sort on Slots by Hourly Rate (Descending):")
    sorted_desc = bubble_sort_slots(parking_slots, key="hourly_rate", ascending=False)
    rates_desc = [s["hourly_rate"] for s in sorted_desc]
    assert rates_desc == sorted(rates_desc, reverse=True), "Rates must be descending"
    print("   Highest rate first:", sorted_desc[0]["slot_id"], f"(Rs. {sorted_desc[0]['hourly_rate']}/hr)")

    # 7. Insertion Sort on Completed Records by Duration
    print("\n7. Testing Insertion Sort on History Records by Duration:")
    sorted_by_dur = insertion_sort_records_by_duration(initial_completed_history, ascending=True)
    durations = [r["duration_hours"] for r in sorted_by_dur]
    print("   Sorted Durations:", durations)
    assert durations == sorted(durations), "Durations must be in ascending order"

    # 8. Insertion Sort on Active Records by Vehicle Number
    print("\n8. Testing Insertion Sort on Active Records by Vehicle Plate:")
    sorted_by_plate = insertion_sort_records_by_vehicle_no(initial_active_parked, ascending=True)
    plates = [r["vehicle_number"] for r in sorted_by_plate]
    print("   First 3 sorted plates:", plates[:3])
    assert plates == sorted(plates), "Plates must be alphabetically sorted"

    print("\n" + "=" * 70)
    print("     ALL SEARCHING & SORTING TESTS PASSED SUCCESSFULLY! (8/8)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
