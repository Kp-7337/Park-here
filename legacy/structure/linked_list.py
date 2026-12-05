"""
ActiveParkingLinkedList Implementation (Singly Linked List).
Used to maintain dynamic chains of currently parked vehicles in the smart parking system.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""


class ParkingNode:
    def __init__(self, record):
        """
        Initialize a singly linked list node holding an active parking record.
        :param record: Dictionary containing parking session details.
        """
        self.record = record
        self.next = None


class ActiveParkingLinkedList:
    def __init__(self):
        """Initialize an empty linked list for active parked vehicles."""
        self.head = None

    def add_record(self, record):
        """
        Append a new parking record node to the end of the linked list.
        :param record: Parking record dictionary to add.
        """
        new_node = ParkingNode(record)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def insert_at_beginning(self, record):
        """
        Prepend a new parking record to the front of the linked list.
        :param record: Parking record dictionary.
        """
        new_node = ParkingNode(record)
        new_node.next = self.head
        self.head = new_node

    def display_records(self):
        """Traverse the linked list and display all active parking sessions."""
        if self.head is None:
            print("No active vehicles parked in the system.")
            return

        print("\nActive Parked Vehicles (Traversing Linked List):")
        current = self.head
        idx = 1
        while current is not None:
            rec = current.record
            pid = rec.get("parking_id", "N/A")
            vnum = rec.get("vehicle_number", "N/A")
            cname = rec.get("customer_name", "N/A")
            slot = rec.get("slot_id", "N/A")
            vtype = rec.get("vehicle_type", "N/A")
            etime = rec.get("entry_time", "N/A")
            print(f" [{idx}] ID: #{pid} | Plate: {vnum} | Slot: {slot} | Type: {vtype} | Driver: {cname} | In: {etime}")
            current = current.next
            idx += 1

    def search_by_parking_id(self, parking_id):
        """
        Search for an active parking record by unique parking ID.
        :param parking_id: Integer or string parking ID.
        :return: Parking record dictionary if found, else None.
        """
        current = self.head
        while current is not None:
            if str(current.record.get("parking_id")) == str(parking_id):
                return current.record
            current = current.next
        return None

    def search_by_vehicle_number(self, vehicle_number):
        """
        Search for an active parking record by license plate (case-insensitive).
        :param vehicle_number: String vehicle number.
        :return: Parking record dictionary if found, else None.
        """
        target = vehicle_number.strip().upper()
        current = self.head
        while current is not None:
            if current.record.get("vehicle_number", "").strip().upper() == target:
                return current.record
            current = current.next
        return None

    def search_by_slot_id(self, slot_id):
        """
        Search for an active parking record by assigned slot identifier.
        :param slot_id: String slot ID (e.g. 'B-03').
        :return: Parking record dictionary if found, else None.
        """
        target = slot_id.strip().upper()
        current = self.head
        while current is not None:
            if current.record.get("slot_id", "").strip().upper() == target:
                return current.record
            current = current.next
        return None

    def delete_record(self, parking_id):
        """
        Remove a parking record node from the linked list when vehicle exits.
        :param parking_id: Integer or string parking ID to delete.
        :return: True if deleted successfully, False otherwise.
        """
        if self.head is None:
            print("Linked list is empty. No parking records to delete.")
            return False

        # If head node matches
        if str(self.head.record.get("parking_id")) == str(parking_id):
            deleted_rec = self.head.record
            self.head = self.head.next
            print(f"Parking record #{parking_id} removed from active linked list.")
            return True

        current = self.head
        while current.next is not None:
            if str(current.next.record.get("parking_id")) == str(parking_id):
                deleted_rec = current.next.record
                current.next = current.next.next
                print(f"Parking record #{parking_id} removed from active linked list.")
                return True
            current = current.next

        print(f"Parking record #{parking_id} not found in active linked list.")
        return False

    def get_all_records(self):
        """
        Return a standard Python list of all active parking record dictionaries.
        :return: List of record dictionaries.
        """
        records = []
        current = self.head
        while current is not None:
            records.append(current.record)
            current = current.next
        return records

    def is_empty(self):
        """Check if the linked list has no records."""
        return self.head is None

    def count(self):
        """Return the total number of active records stored in the linked list."""
        cnt = 0
        current = self.head
        while current is not None:
            cnt += 1
            current = current.next
        return cnt

    def clear(self):
        """Clear all nodes from the linked list."""
        self.head = None
