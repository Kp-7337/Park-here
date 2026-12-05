"""
Searching and Sorting module for Smart Parking Management & Navigation System.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
Course: MCA - Semester I
Subject: Data Structure Using Python (26MCAC102)

Contains:
- Linear Search: Search parking slots and vehicle records sequentially O(n).
- Binary Search: Fast divide-and-conquer search on sorted arrays O(log n).
- Bubble Sort: Repeated adjacent element comparison and swapping O(n^2).
- Insertion Sort: Incremental sorted subarray construction O(n^2) / O(n) best.
"""


# ==========================================================
# 1. SEARCHING ALGORITHMS
# ==========================================================

def linear_search_slot_by_id(slots, slot_id):
    """
    Search for a parking slot by slot ID using Linear Search.
    Time Complexity: Best O(1), Worst O(n).
    Space Complexity: O(1).
    :param slots: List of slot dictionaries.
    :param slot_id: String slot ID to find.
    :return: (Slot dictionary or None, comparisons_count)
    """
    target = slot_id.strip().upper()
    comparisons = 0
    for s in slots:
        comparisons += 1
        if s.get("slot_id", "").strip().upper() == target:
            return s, comparisons
    return None, comparisons


def linear_search_record_by_vehicle(records, vehicle_number):
    """
    Search for a vehicle parking record by license plate using Linear Search.
    :param records: List of record dictionaries.
    :param vehicle_number: Vehicle plate string.
    :return: (Record dictionary or None, comparisons_count)
    """
    target = vehicle_number.strip().upper()
    comparisons = 0
    for r in records:
        comparisons += 1
        if r.get("vehicle_number", "").strip().upper() == target:
            return r, comparisons
    return None, comparisons


def linear_search_record_by_id(records, parking_id):
    """
    Search for a parking record by parking ID using Linear Search.
    :param records: List of record dictionaries.
    :param parking_id: Integer or string parking ID.
    :return: (Record dictionary or None, comparisons_count)
    """
    target_str = str(parking_id).strip()
    comparisons = 0
    for r in records:
        comparisons += 1
        if str(r.get("parking_id")).strip() == target_str:
            return r, comparisons
    return None, comparisons


def binary_search_record_by_id(sorted_records, parking_id):
    """
    Search for a parking record by parking ID using Binary Search on a sorted array.
    Time Complexity: Best O(1), Worst O(log n).
    Space Complexity: O(1).
    :param sorted_records: List of records pre-sorted in ascending order of parking_id.
    :param parking_id: Integer parking ID to search.
    :return: (Record dictionary or None, comparisons_count, path_indices)
    """
    target = int(parking_id)
    low = 0
    high = len(sorted_records) - 1
    comparisons = 0
    path = []

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_id = int(sorted_records[mid].get("parking_id", 0))
        path.append(mid_id)

        if mid_id == target:
            return sorted_records[mid], comparisons, path
        elif mid_id < target:
            low = mid + 1
        else:
            high = mid - 1

    return None, comparisons, path


def binary_search_slot_by_id(sorted_slots, slot_id):
    """
    Search for a slot by slot_id using Binary Search on sorted slot array.
    :param sorted_slots: List of slots sorted by slot_id alphabetically.
    :param slot_id: Target slot identifier.
    :return: (Slot dictionary or None, comparisons_count, path_ids)
    """
    target = slot_id.strip().upper()
    low = 0
    high = len(sorted_slots) - 1
    comparisons = 0
    path = []

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_id = sorted_slots[mid].get("slot_id", "").strip().upper()
        path.append(mid_id)

        if mid_id == target:
            return sorted_slots[mid], comparisons, path
        elif mid_id < target:
            low = mid + 1
        else:
            high = mid - 1

    return None, comparisons, path


# ==========================================================
# 2. SORTING ALGORITHMS
# ==========================================================

def bubble_sort_slots(slots, key="slot_id", ascending=True):
    """
    Sort parking slots using Bubble Sort.
    Bubble Sort compares adjacent elements and swaps them if in wrong order.
    Time Complexity: Best O(n) (with early termination), Worst O(n^2).
    Space Complexity: O(1) in-place.
    :param slots: List of slot dictionaries.
    :param key: Attribute to sort by ('slot_id', 'hourly_rate', 'zone').
    :param ascending: True for ascending, False for descending.
    :return: New sorted list of slot dictionaries.
    """
    arr = [s.copy() for s in slots]
    n = len(arr)

    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            val1 = arr[j].get(key)
            val2 = arr[j + 1].get(key)

            # Compare based on order
            condition = (val1 > val2) if ascending else (val1 < val2)
            if condition:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


def insertion_sort_records_by_duration(records, ascending=True):
    """
    Sort parking records by duration (or fee) using Insertion Sort.
    Insertion Sort builds the final sorted array one item at a time by shifting elements.
    Time Complexity: Best O(n), Worst O(n^2).
    Space Complexity: O(1) in-place.
    :param records: List of parking record dictionaries.
    :param ascending: True for ascending, False for descending.
    :return: New sorted list of records.
    """
    arr = [r.copy() for r in records]
    n = len(arr)

    for i in range(1, n):
        key_item = arr[i]
        key_val = float(key_item.get("duration_hours", key_item.get("total_fee", 0.0)))
        j = i - 1

        while j >= 0:
            current_val = float(arr[j].get("duration_hours", arr[j].get("total_fee", 0.0)))
            condition = (current_val > key_val) if ascending else (current_val < key_val)
            if condition:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key_item

    return arr


def insertion_sort_records_by_vehicle_no(records, ascending=True):
    """
    Sort parking records alphabetically by vehicle license plate using Insertion Sort.
    :param records: List of record dictionaries.
    :param ascending: Sort direction.
    :return: New sorted list of records.
    """
    arr = [r.copy() for r in records]
    n = len(arr)

    for i in range(1, n):
        key_item = arr[i]
        key_val = str(key_item.get("vehicle_number", "")).upper()
        j = i - 1

        while j >= 0:
            current_val = str(arr[j].get("vehicle_number", "")).upper()
            condition = (current_val > key_val) if ascending else (current_val < key_val)
            if condition:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key_item

    return arr


def insertion_sort_records_by_id(records, ascending=True):
    """
    Sort parking records numerically by parking ID using Insertion Sort.
    :param records: List of record dictionaries.
    :param ascending: Sort direction.
    :return: New sorted list of records.
    """
    arr = [r.copy() for r in records]
    n = len(arr)

    for i in range(1, n):
        key_item = arr[i]
        key_val = int(key_item.get("parking_id", 0))
        j = i - 1

        while j >= 0:
            current_val = int(arr[j].get("parking_id", 0))
            condition = (current_val > key_val) if ascending else (current_val < key_val)
            if condition:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key_item

    return arr
