"""
Smart Parking Management & Navigation System - Main CLI
Student Name: PATEL KUSH KETANKUMAR
Roll Number: ADT26COMM0726
Course: MCA - Semester I
Subject: Data Structure Using Python (26MCAC102)

Comprehensive Command-Line Interface (CLI) implementing manual data structures:
- Singly Linked List (Active Parked Vehicles)
- FIFO Queue (Waiting Queue)
- Priority Queue (Emergency / VIP Vehicles)
- Stack (LIFO Undo History)
- Binary Search Tree (Fast O(log n) Parking ID Indexing)
- Graph (Parking Facility Navigation with BFS, DFS, and Dijkstra Shortest Path)
- Linear & Binary Searching
- Bubble & Insertion Sorting
"""

import sys
import datetime

from data.sample_data import (
    parking_slots,
    initial_active_parked,
    initial_completed_history,
    initial_waiting_queue,
    initial_priority_queue,
    facility_nodes,
    facility_edges
)
from structure.linked_list import ActiveParkingLinkedList
from structure.queue import VehicleQueue
from structure.priority_queue import PriorityVehicleQueue
from structure.stack import ParkingOperationStack
from structure.binary_search_tree import BinarySearchTree
from structure.graph import ParkingNavigationGraph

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
    display_all_active_vehicles,
    get_system_summary
)

from parking.search_sort import (
    linear_search_slot_by_id,
    linear_search_record_by_vehicle,
    linear_search_record_by_id,
    binary_search_slot_by_id,
    binary_search_record_by_id,
    bubble_sort_slots,
    insertion_sort_records_by_duration,
    insertion_sort_records_by_vehicle_no,
    insertion_sort_records_by_id
)


def setup_navigation_graph():
    """Build and return the facility layout graph."""
    g = ParkingNavigationGraph()
    for name, ntype, desc in facility_nodes:
        g.add_location(name, ntype, desc)
    for loc1, loc2, dist in facility_edges:
        g.add_path(loc1, loc2, dist, bidirectional=True)
    return g


def print_banner():
    """Print student and system header banner."""
    print("\n" + "=" * 70)
    print("      SMART PARKING MANAGEMENT & NAVIGATION SYSTEM")
    print("      Student: PATEL KUSH KETANKUMAR | Roll No: ADT26COMM0726")
    print("      MCA Semester I | Subject: Data Structure Using Python")
    print("=" * 70)


def display_menu():
    """Print the interactive main menu options."""
    print("\n" + "-" * 70)
    print("                    MAIN OPERATION MENU")
    print("-" * 70)
    print("  1.  View Parking Slots & Availability (List)")
    print("  2.  Add New Parking Slot")
    print("  3.  Update Parking Slot Details")
    print("  4.  Delete Parking Slot")
    print("  5.  Search Parking Slot (Linear & Binary Search)")
    print("  6.  Sort Parking Slots (Bubble Sort by Slot ID or Hourly Rate)")
    print("  7.  Park Arriving Vehicle (Slot Allocation / Waiting Queue)")
    print("  8.  Display Active Parked Vehicles (Singly Linked List)")
    print("  9.  Process Vehicle Exit & Billing (Auto Queue Reassignment)")
    print("  10. Manage Waiting Queue (FIFO Order)")
    print("  11. Manage Priority Queue (Emergency & VIP Vehicles)")
    print("  12. Undo Recent Parking Operation (Stack LIFO)")
    print("  13. Search Parking Record by ID using Binary Search Tree (BST)")
    print("  14. Sort Parking Records (Insertion Sort by Duration / Plate)")
    print("  15. Facility Navigation (Graph BFS, DFS & Shortest Path)")
    print("  16. Operational & Revenue Summary Report")
    print("  17. Exit Application")
    print("-" * 70)


def main():
    # Initialize master in-memory state
    master_slots = [s.copy() for s in parking_slots]
    completed_history = [h.copy() for h in initial_completed_history]

    # Initialize manual data structures
    active_linked_list = ActiveParkingLinkedList()
    waiting_queue = VehicleQueue()
    priority_queue = PriorityVehicleQueue()
    action_stack = ParkingOperationStack()
    parking_bst = BinarySearchTree()
    facility_graph = setup_navigation_graph()

    # Populate active parked records into Linked List & BST
    for rec in initial_active_parked:
        active_linked_list.add_record(rec)
        parking_bst.insert(rec["parking_id"], rec)

    # Populate initial waiting queues
    for w in initial_waiting_queue:
        waiting_queue.enqueue(w.copy())

    for pq_item in initial_priority_queue:
        priority_queue.enqueue(pq_item["vehicle"].copy(), pq_item["priority"])

    print_banner()
    print("System initialized with sample parking slots, active sessions, and queues.")

    while True:
        display_menu()
        choice = input("Enter your choice (1-17): ").strip()

        # ----------------------------------------------------
        # 1. View Parking Slots
        # ----------------------------------------------------
        if choice == "1":
            print("\n--- MASTER PARKING SLOTS ---")
            display_slots(master_slots)
            avail = get_available_slots(master_slots)
            occ = get_occupied_slots(master_slots)
            print(f"Total Slots: {len(master_slots)} | Available: {len(avail)} | Occupied: {len(occ)}")

        # ----------------------------------------------------
        # 2. Add New Parking Slot
        # ----------------------------------------------------
        elif choice == "2":
            print("\n--- ADD NEW PARKING SLOT ---")
            sid = input("Enter Slot ID (e.g. D-05): ").strip()
            zone = input("Enter Zone Name (e.g. Zone D): ").strip()
            stype = input("Enter Vehicle Category (Two-Wheeler / Sedan / SUV / Electric Vehicle): ").strip()
            try:
                rate = float(input("Enter Hourly Rate (Rs.): ").strip())
            except ValueError:
                print("Error: Invalid numeric rate.")
                continue

            new_slot = add_parking_slot(master_slots, sid, zone, stype, rate)
            if new_slot:
                action_stack.push({
                    "action_type": "ADD_SLOT",
                    "slot_id": new_slot["slot_id"],
                    "slot_ref": new_slot,
                    "description": f"Added slot {new_slot['slot_id']} to {zone}"
                })

        # ----------------------------------------------------
        # 3. Update Parking Slot
        # ----------------------------------------------------
        elif choice == "3":
            print("\n--- UPDATE PARKING SLOT DETAILS ---")
            sid = input("Enter Slot ID to update: ").strip()
            slot = find_slot_by_id(master_slots, sid)
            if not slot:
                print(f"Error: Slot '{sid}' not found.")
                continue

            print(f"Current details: Zone={slot['zone']} | Type={slot['slot_type']} | Rate=Rs.{slot['hourly_rate']}")
            n_zone = input(f"New Zone [{slot['zone']}]: ").strip() or slot['zone']
            n_type = input(f"New Type [{slot['slot_type']}]: ").strip() or slot['slot_type']
            n_rate_str = input(f"New Rate [{slot['hourly_rate']}]: ").strip()
            n_rate = float(n_rate_str) if n_rate_str else slot['hourly_rate']

            update_parking_slot(master_slots, sid, zone=n_zone, slot_type=n_type, hourly_rate=n_rate)

        # ----------------------------------------------------
        # 4. Delete Parking Slot
        # ----------------------------------------------------
        elif choice == "4":
            print("\n--- DELETE PARKING SLOT ---")
            sid = input("Enter Slot ID to delete: ").strip()
            delete_parking_slot(master_slots, sid)

        # ----------------------------------------------------
        # 5. Search Parking Slot
        # ----------------------------------------------------
        elif choice == "5":
            print("\n--- SEARCH PARKING SLOTS ---")
            print("1. Linear Search (Unsorted)")
            print("2. Binary Search (Requires Sorted Slot List)")
            sub = input("Choose search method (1 or 2): ").strip()
            sid = input("Enter Slot ID to search: ").strip()

            if sub == "1":
                found, steps = linear_search_slot_by_id(master_slots, sid)
                if found:
                    print(f"\n[Linear Search] Found '{sid}' in {steps} comparisons:")
                    print(f"  Zone: {found['zone']} | Type: {found['slot_type']} | Rate: Rs.{found['hourly_rate']} | Occupied: {found['is_occupied']}")
                else:
                    print(f"\n[Linear Search] Slot '{sid}' not found after {steps} comparisons.")
            elif sub == "2":
                sorted_slots = bubble_sort_slots(master_slots, key="slot_id", ascending=True)
                found, steps, path = binary_search_slot_by_id(sorted_slots, sid)
                if found:
                    print(f"\n[Binary Search] Found '{sid}' in {steps} comparisons!")
                    print(f"  Binary Search Path: {' -> '.join(path)}")
                    print(f"  Zone: {found['zone']} | Type: {found['slot_type']} | Rate: Rs.{found['hourly_rate']} | Occupied: {found['is_occupied']}")
                else:
                    print(f"\n[Binary Search] Slot '{sid}' not found after {steps} comparisons. Path: {path}")

        # ----------------------------------------------------
        # 6. Sort Parking Slots (Bubble Sort)
        # ----------------------------------------------------
        elif choice == "6":
            print("\n--- SORT PARKING SLOTS (BUBBLE SORT) ---")
            print("1. Sort by Slot ID (Alphabetical)")
            print("2. Sort by Hourly Rate (Numeric)")
            sub = input("Choose sort key (1 or 2): ").strip()
            key = "slot_id" if sub == "1" else "hourly_rate"
            order = input("Sort order: (1) Ascending (2) Descending [default 1]: ").strip()
            asc = (order != "2")

            print("\nBefore Sorting (First 5 slots):")
            for s in master_slots[:5]:
                print(f"  {s['slot_id']} | {s['zone']} | Rs. {s['hourly_rate']}/hr")

            sorted_s = bubble_sort_slots(master_slots, key=key, ascending=asc)
            print(f"\nAfter Bubble Sort by '{key}' ({'Ascending' if asc else 'Descending'}):")
            display_slots(sorted_s)

        # ----------------------------------------------------
        # 7. Park Arriving Vehicle
        # ----------------------------------------------------
        elif choice == "7":
            print("\n--- PARK ARRIVING VEHICLE (SLOT ALLOCATION) ---")
            plate = input("Enter Vehicle License Plate (e.g. GJ-01-AB-1234): ").strip()
            name = input("Enter Driver / Customer Name: ").strip()
            phone = input("Enter Phone Number: ").strip()
            print("Select Vehicle Category:")
            print("  1. Two-Wheeler (Motorbike/Scooter)")
            print("  2. Sedan / Hatchback (Compact Car)")
            print("  3. SUV / Large Vehicle")
            print("  4. Electric Vehicle (EV)")
            t_choice = input("Enter category choice (1-4): ").strip()
            types_map = {
                "1": "Two-Wheeler",
                "2": "Sedan",
                "3": "SUV",
                "4": "Electric Vehicle"
            }
            vtype = types_map.get(t_choice, "Sedan")

            print("Select Priority Tier:")
            print("  1. Emergency (Ambulance, Fire, Police)")
            print("  2. VIP / Staff / Disability Priority")
            print("  3. Standard Regular Customer")
            p_choice = input("Enter priority tier (1-3) [default 3]: ").strip()
            priority = int(p_choice) if p_choice in ("1", "2", "3") else 3

            vdata = {
                "vehicle_number": plate,
                "customer_name": name,
                "phone": phone,
                "vehicle_type": vtype,
                "priority": priority
            }

            rec, msg = allocate_slot(
                master_slots, vdata, active_linked_list, parking_bst,
                completed_history, waiting_queue, priority_queue
            )
            if rec:
                display_parking_ticket(rec)
                action_stack.push({
                    "action_type": "ALLOCATE_SLOT",
                    "parking_id": rec["parking_id"],
                    "slot_id": rec["slot_id"],
                    "record_ref": rec,
                    "description": f"Parked {rec['vehicle_number']} in Slot {rec['slot_id']}"
                })
            else:
                print(msg)

        # ----------------------------------------------------
        # 8. Display Active Parked Vehicles (Linked List)
        # ----------------------------------------------------
        elif choice == "8":
            print("\n--- ACTIVE PARKED VEHICLES (LINKED LIST) ---")
            active_linked_list.display_records()
            print(f"Total Parked Vehicles in Linked List: {active_linked_list.count()}")

        # ----------------------------------------------------
        # 9. Vehicle Exit & Billing
        # ----------------------------------------------------
        elif choice == "9":
            print("\n--- VEHICLE EXIT & BILLING ---")
            search_key = input("Enter Parking ID or Vehicle License Plate to exit: ").strip()

            target_pid = None
            if search_key.isdigit():
                target_pid = int(search_key)
            else:
                rec = active_linked_list.search_by_vehicle_number(search_key)
                if rec:
                    target_pid = rec["parking_id"]

            if not target_pid:
                print(f"Error: No active parking record found for '{search_key}'.")
                continue

            bill, exit_msg = release_slot(
                master_slots, target_pid, active_linked_list, parking_bst,
                completed_history, waiting_queue, priority_queue, action_stack
            )
            if bill:
                display_exit_bill(bill)
            else:
                print(exit_msg)

        # ----------------------------------------------------
        # 10. Manage Waiting Queue (FIFO)
        # ----------------------------------------------------
        elif choice == "10":
            print("\n--- WAITING QUEUE (FIFO ARRIVAL ORDER) ---")
            waiting_queue.display()
            print(f"Total Waiting Vehicles: {waiting_queue.size()}")
            if not waiting_queue.is_empty():
                sub = input("Options: (1) Manually admit front vehicle (2) Return [default 2]: ").strip()
                if sub == "1":
                    veh = waiting_queue.dequeue()
                    print(f"Attempting to allocate slot for waiting vehicle '{veh['vehicle_number']}'...")
                    rec, msg = allocate_slot(
                        master_slots, veh, active_linked_list, parking_bst,
                        completed_history, waiting_queue, priority_queue
                    )
                    if rec:
                        display_parking_ticket(rec)
                    else:
                        print(msg)

        # ----------------------------------------------------
        # 11. Manage Priority Queue
        # ----------------------------------------------------
        elif choice == "11":
            print("\n--- PRIORITY VEHICLE QUEUE (EMERGENCY & VIP) ---")
            priority_queue.display()
            print(f"Total Priority Vehicles Waiting: {priority_queue.size()}")
            if not priority_queue.is_empty():
                sub = input("Options: (1) Manually admit top priority vehicle (2) Return [default 2]: ").strip()
                if sub == "1":
                    veh = priority_queue.dequeue()
                    print(f"Admitting priority vehicle '{veh['vehicle_number']}'...")
                    rec, msg = allocate_slot(
                        master_slots, veh, active_linked_list, parking_bst,
                        completed_history, waiting_queue, priority_queue
                    )
                    if rec:
                        display_parking_ticket(rec)
                    else:
                        print(msg)

        # ----------------------------------------------------
        # 12. Undo Recent Operation (Stack LIFO)
        # ----------------------------------------------------
        elif choice == "12":
            print("\n--- UNDO RECENT PARKING OPERATION (STACK LIFO) ---")
            print("1. View Top Action in Stack (Peek)")
            print("2. Display All Stack Actions")
            print("3. Undo Most Recent Operation (Pop)")
            sub = input("Choose action (1-3): ").strip()

            if sub == "1":
                top = action_stack.peek()
                if top:
                    print(f"Top Action: [{top.get('action_type')}] {top.get('description')}")
                else:
                    print("Operation stack is empty.")
            elif sub == "2":
                action_stack.display()
            elif sub == "3":
                undone = action_stack.pop()
                if not undone:
                    print("Nothing to undo.")
                    continue

                act_type = undone.get("action_type")
                pid = undone.get("parking_id")
                slot_id = undone.get("slot_id")

                if act_type == "ALLOCATE_SLOT":
                    # Undo allocation: release slot
                    slot = find_slot_by_id(master_slots, slot_id)
                    if slot:
                        slot["is_occupied"] = False
                        slot["current_parking_id"] = None
                    active_linked_list.delete_record(pid)
                    parking_bst.delete(pid)
                    print(f"SUCCESS: Undid vehicle allocation for #{pid}. Slot '{slot_id}' is now free.")

                elif act_type == "VEHICLE_EXIT":
                    # Undo exit: restore active record
                    act_rec = undone.get("active_record")
                    comp_rec = undone.get("completed_record")
                    slot = find_slot_by_id(master_slots, slot_id)
                    if slot and not slot.get("is_occupied"):
                        slot["is_occupied"] = True
                        slot["current_parking_id"] = pid
                        active_linked_list.add_record(act_rec)
                        parking_bst.insert(pid, act_rec)
                        if comp_rec in completed_history:
                            completed_history.remove(comp_rec)
                        print(f"SUCCESS: Undid exit for vehicle #{pid}. Restored to active parked state in Slot '{slot_id}'.")
                    else:
                        print(f"Cannot undo exit: Slot '{slot_id}' has already been reoccupied by another vehicle.")

                elif act_type == "ADD_SLOT":
                    sref = undone.get("slot_ref")
                    if sref in master_slots:
                        master_slots.remove(sref)
                        print(f"SUCCESS: Undid slot addition for '{slot_id}'.")

        # ----------------------------------------------------
        # 13. Search Parking Record by ID using BST
        # ----------------------------------------------------
        elif choice == "13":
            print("\n--- SEARCH RECORD USING BINARY SEARCH TREE (BST) ---")
            print("1. Display All Records in Sorted Order of Parking ID (Inorder)")
            print("2. Search Record by Parking ID (Logarithmic O(log n))")
            sub = input("Choose option (1 or 2): ").strip()

            if sub == "1":
                parking_bst.display_inorder()
            elif sub == "2":
                try:
                    target_id = int(input("Enter Parking ID to search: ").strip())
                except ValueError:
                    print("Error: Invalid numeric Parking ID.")
                    continue

                node, steps, path = parking_bst.search(target_id)
                if node:
                    print(f"\nSUCCESS: Parking Record #{target_id} found in BST!")
                    print(f"Comparisons required : {steps}")
                    print(f"BST Search Path      : {' -> '.join(map(str, path))}")
                    rec = node.record
                    if rec:
                        print(f"Vehicle Plate        : {rec.get('vehicle_number')}")
                        print(f"Driver Name          : {rec.get('customer_name')}")
                        print(f"Allocated Slot       : {rec.get('slot_id')} ({rec.get('zone')})")
                        print(f"Vehicle Category     : {rec.get('vehicle_type')}")
                        print(f"Entry Timestamp      : {rec.get('entry_time')}")
                else:
                    print(f"\nParking Record #{target_id} NOT found in BST.")
                    print(f"Comparisons before terminating : {steps}")
                    print(f"Search Path Checked            : {' -> '.join(map(str, path)) if path else 'Empty Tree'}")

        # ----------------------------------------------------
        # 14. Sort Parking Records (Insertion Sort)
        # ----------------------------------------------------
        elif choice == "14":
            print("\n--- SORT PARKING RECORDS (INSERTION SORT) ---")
            print("1. Sort History Records by Billed Duration")
            print("2. Sort Active Records by Vehicle License Plate")
            print("3. Sort Active Records by Parking ID")
            sub = input("Choose sort option (1-3): ").strip()

            if sub == "1":
                sorted_hist = insertion_sort_records_by_duration(completed_history, ascending=True)
                print("\nCompleted Parking Sessions Sorted by Duration (Ascending):")
                print(f"{'ID':<8}{'Plate':<16}{'Duration (hrs)':<16}{'Total Fee (Rs)':<16}{'Slot':<10}")
                print("-" * 66)
                for h in sorted_hist:
                    print(f"#{h['parking_id']:<7}{h['vehicle_number']:<16}{h['duration_hours']:<16.2f}{h['total_fee']:<16.2f}{h['slot_id']:<10}")

            elif sub == "2":
                active_recs = active_linked_list.get_all_records()
                sorted_plates = insertion_sort_records_by_vehicle_no(active_recs, ascending=True)
                print("\nActive Parked Vehicles Sorted Alphabetically by License Plate:")
                display_all_active_vehicles(sorted_plates)

            elif sub == "3":
                active_recs = active_linked_list.get_all_records()
                sorted_ids = insertion_sort_records_by_id(active_recs, ascending=True)
                print("\nActive Parked Vehicles Sorted by Parking ID:")
                display_all_active_vehicles(sorted_ids)

        # ----------------------------------------------------
        # 15. Facility Navigation (Graph BFS, DFS & Dijkstra)
        # ----------------------------------------------------
        elif choice == "15":
            print("\n--- PARKING FACILITY NAVIGATION (GRAPH) ---")
            facility_graph.display_graph()

            print("\nNavigation Options:")
            print("1. Breadth-First Search (BFS Layer-by-Layer)")
            print("2. Depth-First Search (DFS Deep Route)")
            print("3. Dijkstra's Shortest Path Navigation with Exact Distance")
            sub = input("Choose navigation option (1-3): ").strip()

            locs = facility_graph.get_locations()
            print("\nAvailable Locations:")
            for idx, loc in enumerate(locs, start=1):
                print(f"  {idx}. {loc}")

            if sub in ("1", "2"):
                s_choice = input("Select starting location (number or name) [default 1]: ").strip()
                start_name = locs[int(s_choice) - 1] if s_choice.isdigit() and 1 <= int(s_choice) <= len(locs) else (s_choice or locs[0])

                if sub == "1":
                    facility_graph.bfs(start_name)
                else:
                    facility_graph.dfs(start_name)

            elif sub == "3":
                s_choice = input("Select START location [default 1]: ").strip()
                start_name = locs[int(s_choice) - 1] if s_choice.isdigit() and 1 <= int(s_choice) <= len(locs) else (s_choice or locs[0])

                d_choice = input("Select DESTINATION location [default 6]: ").strip()
                dest_name = locs[int(d_choice) - 1] if d_choice.isdigit() and 1 <= int(d_choice) <= len(locs) else (d_choice or locs[5])

                print(f"\nComputing Shortest Route from '{start_name}' to '{dest_name}' using Dijkstra's Algorithm...")
                path, dist = facility_graph.dijkstra(start_name, dest_name)
                if path:
                    print(f"OPTIMAL DRIVING/WALKING ROUTE:")
                    print("  " + "  ===>  ".join(path))
                    print(f"TOTAL DISTANCE: {dist} meters")
                else:
                    print("No route found between these locations.")

        # ----------------------------------------------------
        # 16. Operational & Revenue Summary Report
        # ----------------------------------------------------
        elif choice == "16":
            print("\n--- OPERATIONAL & REVENUE SUMMARY REPORT ---")
            summary = get_system_summary(
                master_slots, active_linked_list, completed_history,
                waiting_queue, priority_queue
            )
            print("=" * 55)
            print(f" Total Parking Slots Registered : {summary['total_slots']}")
            print(f" Currently Occupied Slots       : {summary['occupied_slots']} ({summary['occupancy_rate']}%)")
            print(f" Currently Available Slots      : {summary['available_slots']}")
            print(f" Vehicles in Standard Queue     : {summary['waiting_regular']}")
            print(f" Vehicles in Priority Queue     : {summary['waiting_prio']}")
            print(f" Total Completed Sessions       : {summary['completed_sessions']}")
            print(f" Total Revenue Collected        : Rs. {summary['total_revenue']:.2f}")
            print("=" * 55)

        # ----------------------------------------------------
        # 17. Exit Application
        # ----------------------------------------------------
        elif choice == "17":
            print("\nThank you for using the Smart Parking Management & Navigation System!")
            print("Academic Project by PATEL KUSH KETANKUMAR (ADT26COMM0726).")
            print("Goodbye!\n")
            sys.exit(0)

        else:
            print("Invalid selection! Please enter a number between 1 and 17.")


if __name__ == "__main__":
    main()
