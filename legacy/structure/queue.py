"""
VehicleQueue Implementation (FIFO - First-In, First-Out).
Used for managing vehicles waiting for parking slots in strict arrival order.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""


class VehicleQueue:
    def __init__(self):
        """Initialize an empty FIFO waiting vehicle queue."""
        self.queue = []

    def enqueue(self, vehicle):
        """
        Add a vehicle to the rear of the waiting queue.
        :param vehicle: Dictionary containing vehicle and customer information.
        """
        self.queue.append(vehicle)

    def dequeue(self):
        """
        Remove and return the vehicle at the front of the waiting queue.
        :return: Vehicle dictionary if queue has items, else None.
        """
        if self.is_empty():
            print("Waiting queue is empty! No vehicles to dequeue.")
            return None
        return self.queue.pop(0)

    def peek(self):
        """
        Inspect the vehicle at the front of the queue without removing it.
        :return: Vehicle dictionary if queue has items, else None.
        """
        if self.is_empty():
            return None
        return self.queue[0]

    def is_empty(self):
        """Check if the waiting queue has no vehicles."""
        return len(self.queue) == 0

    def size(self):
        """Return the total number of waiting vehicles."""
        return len(self.queue)

    def display(self):
        """Display all waiting vehicles from front to rear."""
        if self.is_empty():
            print("Waiting queue is currently empty.")
            return

        print("\nVehicles in Waiting Queue (Front to Rear - FIFO Order):")
        for idx, veh in enumerate(self.queue, start=1):
            vnum = veh.get("vehicle_number", "N/A")
            cname = veh.get("customer_name", "N/A")
            vtype = veh.get("vehicle_type", "N/A")
            wait_time = veh.get("wait_since", "N/A")
            print(f" [{idx}] Plate: {vnum} | Owner: {cname} | Type: {vtype} | Waiting Since: {wait_time}")

    def get_all(self):
        """Return a copy of all vehicles currently waiting."""
        return list(self.queue)

    def remove_by_vehicle(self, vehicle_number):
        """
        Remove a vehicle from the waiting queue by its license plate.
        Useful when a waiting driver decides to leave.
        :param vehicle_number: String license plate to remove.
        :return: Removed vehicle dictionary if found, else None.
        """
        target_plate = vehicle_number.strip().upper()
        for idx, veh in enumerate(self.queue):
            if veh.get("vehicle_number", "").strip().upper() == target_plate:
                return self.queue.pop(idx)
        return None

    def clear(self):
        """Clear all entries from the waiting queue."""
        self.queue.clear()
