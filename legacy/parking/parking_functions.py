"""
Core business logic and management functions for Smart Parking Management & Navigation System.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
Course: MCA - Semester I
Subject: Data Structure Using Python (26MCAC102)

Contains:
- Parking slot operations (Display, Add, Update, Delete, Check Availability)
- Vehicle registration and entry management
- Parking fee calculation based on elapsed duration and hourly rates
- Vehicle exit, billing, slot release, and automatic waiting queue assignment
- Summary KPIs and transaction logging
"""

import datetime
from math import ceil


def display_slots(slots):
    """
    Print a formatted console table of all parking slots.
    :param slots: List of parking slot dictionaries.
    """
    if not slots:
        print("No parking slots registered in the system.")
        return

    print("\n" + "-" * 75)
    print(f"{'Slot ID':<10}{'Zone':<12}{'Type':<22}{'Rate (Rs/hr)':<15}{'Status':<16}")
    print("-" * 75)
    for s in slots:
        status_str = f"Occupied (#{s['current_parking_id']})" if s.get("is_occupied") else "AVAILABLE"
        print(f"{s['slot_id']:<10}{s['zone']:<12}{s['slot_type']:<22}{s['hourly_rate']:<15.2f}{status_str:<16}")
    print("-" * 75)


def find_slot_by_id(slots, slot_id):
    """
    Find a parking slot dictionary by slot_id.
    :param slots: List of slot dictionaries.
    :param slot_id: String slot ID (e.g. 'B-03').
    :return: Slot dictionary if found, else None.
    """
    target = slot_id.strip().upper()
    for s in slots:
        if s.get("slot_id", "").strip().upper() == target:
            return s
    return None


def add_parking_slot(slots, slot_id, zone, slot_type, hourly_rate):
    """
    Add a new parking slot with validation.
    :param slots: List of slot dictionaries.
    :param slot_id: String unique identifier.
    :param zone: String zone name.
    :param slot_type: Vehicle category supported.
    :param hourly_rate: Rate in Rupees per hour.
    :return: Created slot dictionary, or None if validation fails.
    """
    if not slot_id or not slot_id.strip():
        print("Error: Slot ID cannot be empty.")
        return None

    slot_id_clean = slot_id.strip().upper()
    if find_slot_by_id(slots, slot_id_clean) is not None:
        print(f"Error: Slot ID '{slot_id_clean}' already exists.")
        return None

    if not zone or not zone.strip():
        print("Error: Zone name cannot be empty.")
        return None

    if not slot_type or not slot_type.strip():
        print("Error: Slot vehicle type cannot be empty.")
        return None

    try:
        rate = float(hourly_rate)
        if rate <= 0:
            print("Error: Hourly rate must be greater than zero.")
            return None
    except (ValueError, TypeError):
        print("Error: Invalid number provided for hourly rate.")
        return None

    new_slot = {
        "slot_id": slot_id_clean,
        "zone": zone.strip(),
        "slot_type": slot_type.strip(),
        "hourly_rate": round(rate, 2),
        "is_occupied": False,
        "current_parking_id": None
    }
    slots.append(new_slot)
    print(f"Success: Parking Slot '{slot_id_clean}' added to {zone.strip()}.")
    return new_slot


def update_parking_slot(slots, slot_id, zone=None, slot_type=None, hourly_rate=None):
    """
    Update slot configuration details.
    :param slots: List of slot dictionaries.
    :param slot_id: Slot ID to update.
    :param zone: Optional new zone name.
    :param slot_type: Optional new slot type.
    :param hourly_rate: Optional new rate.
    :return: Updated slot dict, or None if not found or invalid.
    """
    slot = find_slot_by_id(slots, slot_id)
    if slot is None:
        print(f"Error: Slot ID '{slot_id}' not found.")
        return None

    if zone is not None and zone.strip():
        slot["zone"] = zone.strip()

    if slot_type is not None and slot_type.strip():
        slot["slot_type"] = slot_type.strip()

    if hourly_rate is not None:
        try:
            r = float(hourly_rate)
            if r > 0:
                slot["hourly_rate"] = round(r, 2)
            else:
                print("Error: Hourly rate must be positive.")
                return None
        except ValueError:
            print("Error: Invalid rate value.")
            return None

    print(f"Success: Slot '{slot_id}' details updated successfully.")
    return slot


def delete_parking_slot(slots, slot_id):
    """
    Delete a parking slot from the system if it is not currently occupied.
    :param slots: List of slot dictionaries.
    :param slot_id: Slot ID to remove.
    :return: True if deleted, False otherwise.
    """
    slot = find_slot_by_id(slots, slot_id)
    if slot is None:
        print(f"Error: Slot ID '{slot_id}' not found.")
        return False

    if slot.get("is_occupied"):
        print(f"Error: Slot '{slot_id}' is currently occupied by vehicle #{slot.get('current_parking_id')}. Cannot delete.")
        return False

    slots.remove(slot)
    print(f"Success: Parking Slot '{slot_id}' deleted successfully.")
    return True


def get_available_slots(slots, vehicle_type=None):
    """
    Return list of currently unoccupied slots, optionally filtered by vehicle type.
    :param slots: Master slot list.
    :param vehicle_type: Optional vehicle type string.
    :return: List of available slot dictionaries.
    """
    available = [s for s in slots if not s.get("is_occupied")]
    if vehicle_type and vehicle_type.strip():
        vtype_lower = vehicle_type.strip().lower()
        filtered = [s for s in available if vtype_lower in s.get("slot_type", "").lower() or s.get("slot_type", "").lower() in vtype_lower]
        return filtered if filtered else available  # fallback to any available if specific zone full
    return available


def get_occupied_slots(slots):
    """Return list of currently occupied slots."""
    return [s for s in slots if s.get("is_occupied")]


def find_suitable_slot(slots, vehicle_type):
    """
    Find the most suitable available slot for the given vehicle type.
    :param slots: Master slot list.
    :param vehicle_type: String vehicle type.
    :return: Slot dictionary if available, else None.
    """
    avail = get_available_slots(slots, vehicle_type)
    return avail[0] if avail else None


def generate_parking_id(active_list, history_list):
    """
    Generate next unique sequential parking transaction ID.
    :param active_list: List of active record dicts.
    :param history_list: List of completed record dicts.
    :return: Integer unique ID.
    """
    all_ids = []
    for r in active_list:
        pid = r.get("parking_id")
        if isinstance(pid, int):
            all_ids.append(pid)
    for r in history_list:
        pid = r.get("parking_id")
        if isinstance(pid, int):
            all_ids.append(pid)

    return max(all_ids, default=1000) + 1


def calculate_parking_fee(entry_time_str, exit_time_str, hourly_rate, vehicle_type="Sedan"):
    """
    Calculate parking duration in hours and total fee based on hourly rate.
    Duration is calculated accurately with a minimum charge of 1.0 hour.
    :param entry_time_str: Format 'YYYY-MM-DD HH:MM:SS'
    :param exit_time_str: Format 'YYYY-MM-DD HH:MM:SS'
    :param hourly_rate: Rate in Rs. per hour.
    :param vehicle_type: Vehicle type string.
    :return: (duration_hours_float, total_fee_float)
    """
    fmt = "%Y-%m-%d %H:%M:%S"
    try:
        t_in = datetime.datetime.strptime(entry_time_str, fmt)
        t_out = datetime.datetime.strptime(exit_time_str, fmt)
    except (ValueError, TypeError):
        # Fallback if timestamps cannot be parsed
        return 1.0, round(hourly_rate, 2)

    diff = t_out - t_in
    total_seconds = max(diff.total_seconds(), 60)  # at least 1 minute
    hours = total_seconds / 3600.0

    # Academic billing rule: minimum 1.0 hour, rounded to 2 decimal places
    billable_hours = max(hours, 1.0)
    total_fee = round(billable_hours * hourly_rate, 2)

    return round(billable_hours, 2), total_fee


def allocate_slot(slots, vehicle_data, active_linked_list, bst, history_list, waiting_queue=None, priority_queue=None, target_slot_id=None):
    """
    Allocate a parking slot to an arriving vehicle.
    If parking is full, adds vehicle to waiting queue or priority queue.
    :param slots: List of slots.
    :param vehicle_data: Dict with plate, name, phone, vehicle_type, priority.
    :param active_linked_list: ActiveParkingLinkedList instance.
    :param bst: BinarySearchTree instance.
    :param history_list: Completed parking history list.
    :param waiting_queue: VehicleQueue instance (optional).
    :param priority_queue: PriorityVehicleQueue instance (optional).
    :param target_slot_id: Specific slot requested by user (optional).
    :return: (record_dict or None, status_message)
    """
    plate = vehicle_data.get("vehicle_number", "").strip().upper()
    if not plate:
        return None, "Error: Vehicle license plate cannot be empty."

    # Check for duplicate parked vehicle
    existing = active_linked_list.search_by_vehicle_number(plate)
    if existing:
        return None, f"Error: Vehicle '{plate}' is already parked in Slot '{existing.get('slot_id')}'- duplicate entry prevented."

    # Slot selection
    slot = None
    if target_slot_id:
        target_s = find_slot_by_id(slots, target_slot_id)
        if target_s and not target_s.get("is_occupied"):
            slot = target_s
        else:
            return None, f"Error: Requested slot '{target_slot_id}' is either occupied or does not exist."
    else:
        slot = find_suitable_slot(slots, vehicle_data.get("vehicle_type", "Sedan"))

    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # If no slot is available, route to Waiting Queue or Priority Queue
    if slot is None:
        prio = vehicle_data.get("priority", 3)
        vehicle_data["wait_since"] = now_str
        if prio in (1, 2) and priority_queue is not None:
            priority_queue.enqueue(vehicle_data, prio)
            msg = f"All suitable slots are FULL! Emergency/VIP Vehicle '{plate}' added to Priority Queue (Rank {prio})."
            print(msg)
            return None, msg
        elif waiting_queue is not None:
            waiting_queue.enqueue(vehicle_data)
            msg = f"All suitable slots are FULL! Vehicle '{plate}' added to FIFO Waiting Queue (Position {waiting_queue.size()})."
            print(msg)
            return None, msg
        else:
            return None, "All parking slots are currently full! No waiting queue available."

    # Allocate slot
    new_pid = generate_parking_id(active_linked_list.get_all_records(), history_list)
    slot["is_occupied"] = True
    slot["current_parking_id"] = new_pid

    entry_record = {
        "parking_id": new_pid,
        "vehicle_number": plate,
        "customer_name": vehicle_data.get("customer_name", "Guest").strip(),
        "phone": vehicle_data.get("phone", "N/A").strip(),
        "vehicle_type": vehicle_data.get("vehicle_type", slot.get("slot_type", "Sedan")),
        "slot_id": slot["slot_id"],
        "zone": slot["zone"],
        "hourly_rate": slot["hourly_rate"],
        "entry_time": vehicle_data.get("entry_time", now_str),
        "priority": vehicle_data.get("priority", 3),
        "status": "Parked"
    }

    # Insert into custom data structures
    active_linked_list.add_record(entry_record)
    bst.insert(new_pid, entry_record)

    msg = f"Success: Vehicle '{plate}' parked in Slot '{slot['slot_id']}' with Parking ID #{new_pid}."
    print(msg)
    return entry_record, msg


def release_slot(slots, parking_id, active_linked_list, bst, history_list, waiting_queue=None, priority_queue=None, action_stack=None):
    """
    Release a parking slot when vehicle exits, calculate fee, and auto-assign to next waiting vehicle.
    :param slots: List of slots.
    :param parking_id: Integer or string parking ID.
    :param active_linked_list: ActiveParkingLinkedList instance.
    :param bst: BinarySearchTree instance.
    :param history_list: Completed parking history list.
    :param waiting_queue: FIFO VehicleQueue.
    :param priority_queue: PriorityVehicleQueue.
    :param action_stack: ParkingOperationStack for undo support.
    :return: (bill_dict or None, status_message)
    """
    record = active_linked_list.search_by_parking_id(parking_id)
    if record is None:
        return None, f"Error: Active parking record with ID #{parking_id} not found."

    slot_id = record.get("slot_id")
    slot = find_slot_by_id(slots, slot_id)

    exit_time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    duration_hrs, total_fee = calculate_parking_fee(
        record.get("entry_time", exit_time_str),
        exit_time_str,
        record.get("hourly_rate", 40.0),
        record.get("vehicle_type", "Sedan")
    )

    completed_record = {
        "parking_id": record["parking_id"],
        "vehicle_number": record["vehicle_number"],
        "customer_name": record["customer_name"],
        "phone": record["phone"],
        "vehicle_type": record["vehicle_type"],
        "slot_id": slot_id,
        "zone": record["zone"],
        "hourly_rate": record["hourly_rate"],
        "entry_time": record["entry_time"],
        "exit_time": exit_time_str,
        "duration_hours": duration_hrs,
        "total_fee": total_fee,
        "payment_status": "Paid",
        "status": "Completed"
    }

    # Record action for undo support before mutating state
    if action_stack is not None:
        undo_action = {
            "action_type": "VEHICLE_EXIT",
            "parking_id": record["parking_id"],
            "slot_id": slot_id,
            "active_record": record.copy(),
            "completed_record": completed_record.copy(),
            "description": f"Vehicle '{record['vehicle_number']}' exited Slot '{slot_id}' (Fee: Rs. {total_fee:.2f})"
        }
        action_stack.push(undo_action)

    # Free the slot
    if slot:
        slot["is_occupied"] = False
        slot["current_parking_id"] = None

    # Remove from active linked list & add to history
    active_linked_list.delete_record(parking_id)
    history_list.append(completed_record)

    msg = f"Vehicle '{record['vehicle_number']}' checked out from Slot '{slot_id}'. Duration: {duration_hrs} hrs | Fee: Rs. {total_fee:.2f}."
    print(msg)

    # AUTOMATIC WAITING QUEUE ASSIGNMENT
    # Check priority queue first, then regular FIFO waiting queue
    next_veh = None
    queue_source = None

    if priority_queue is not None and not priority_queue.is_empty():
        next_veh = priority_queue.dequeue()
        queue_source = "Priority Queue"
    elif waiting_queue is not None and not waiting_queue.is_empty():
        next_veh = waiting_queue.dequeue()
        queue_source = "FIFO Waiting Queue"

    if next_veh is not None and slot is not None:
        auto_record, auto_msg = allocate_slot(
            slots, next_veh, active_linked_list, bst, history_list, target_slot_id=slot_id
        )
        if auto_record:
            auto_info = f"\n[AUTO-REASSIGN] Newly freed Slot '{slot_id}' immediately assigned to {queue_source} vehicle '{next_veh.get('vehicle_number')}'!"
            msg += auto_info
            print(auto_info)

    return completed_record, msg


def display_parking_ticket(record):
    """Print an attractive parking receipt ticket for entering vehicles."""
    print("\n" + "=" * 55)
    print("      SMART PARKING SYSTEM - PARKING TICKET")
    print("=" * 55)
    print(f" Parking Ticket ID : #{record.get('parking_id')}")
    print(f" Vehicle Plate     : {record.get('vehicle_number')}")
    print(f" Driver / Owner    : {record.get('customer_name')}")
    print(f" Contact Phone     : {record.get('phone')}")
    print(f" Vehicle Category  : {record.get('vehicle_type')}")
    print(f" Allocated Slot    : {record.get('slot_id')} ({record.get('zone')})")
    print(f" Hourly Rate       : Rs. {record.get('hourly_rate', 0.0):.2f} / hr")
    print(f" Entry Timestamp   : {record.get('entry_time')}")
    print("-" * 55)
    print(" Please keep this ticket safe until exiting the facility.")
    print("=" * 55 + "\n")


def display_exit_bill(bill):
    """Print a detailed exit invoice receipt with payment breakdown."""
    print("\n" + "=" * 55)
    print("        SMART PARKING SYSTEM - EXIT BILL")
    print("=" * 55)
    print(f" Transaction ID   : #{bill.get('parking_id')}")
    print(f" Vehicle Plate    : {bill.get('vehicle_number')}")
    print(f" Customer Name    : {bill.get('customer_name')}")
    print(f" Slot Released    : {bill.get('slot_id')} ({bill.get('zone')})")
    print(f" Vehicle Type     : {bill.get('vehicle_type')}")
    print(f" Entry Time       : {bill.get('entry_time')}")
    print(f" Exit Time        : {bill.get('exit_time')}")
    print(f" Billed Duration  : {bill.get('duration_hours')} hours")
    print(f" Hourly Rate      : Rs. {bill.get('hourly_rate', 0.0):.2f}")
    print("-" * 55)
    print(f" TOTAL PARKING FEE: Rs. {bill.get('total_fee', 0.0):.2f}")
    print(f" Payment Status   : {bill.get('payment_status', 'Paid')} (Cashless/UPI)")
    print("=" * 55 + "\n")


def display_all_active_vehicles(records):
    """Print formatted table of currently parked vehicles."""
    if not records:
        print("No vehicles are currently parked in the facility.")
        return

    print("\n" + "-" * 85)
    print(f"{'ID':<8}{'Plate':<16}{'Slot':<10}{'Type':<18}{'Driver':<18}{'Entry Time':<20}")
    print("-" * 85)
    for r in records:
        print(f"#{r.get('parking_id'):<7}{r.get('vehicle_number'):<16}{r.get('slot_id'):<10}{r.get('vehicle_type'):<18}{r.get('customer_name'):<18}{r.get('entry_time'):<20}")
    print("-" * 85)


def get_system_summary(slots, active_linked_list, history_list, waiting_queue=None, priority_queue=None):
    """
    Calculate and return key operational performance indicators (KPIs).
    :return: Dictionary containing parking summary metrics.
    """
    total_slots = len(slots)
    occupied_slots = sum(1 for s in slots if s.get("is_occupied"))
    available_slots = total_slots - occupied_slots

    waiting_regular = waiting_queue.size() if waiting_queue else 0
    waiting_prio = priority_queue.size() if priority_queue else 0
    total_waiting = waiting_regular + waiting_prio

    total_revenue = sum(h.get("total_fee", 0.0) for h in history_list)
    completed_sessions = len(history_list)

    occupancy_rate = (occupied_slots / total_slots * 100.0) if total_slots > 0 else 0.0

    return {
        "total_slots": total_slots,
        "occupied_slots": occupied_slots,
        "available_slots": available_slots,
        "waiting_regular": waiting_regular,
        "waiting_prio": waiting_prio,
        "total_waiting": total_waiting,
        "total_revenue": round(total_revenue, 2),
        "completed_sessions": completed_sessions,
        "occupancy_rate": round(occupancy_rate, 1)
    }
