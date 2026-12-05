"""
PriorityVehicleQueue Implementation.
Serves Emergency vehicles (Ambulance, Fire, Police) and VIP/Staff before standard vehicles.
Priority ranking rule:
  - Priority 1: Emergency / Critical Vehicles (Ambulance, Fire, Police)
  - Priority 2: VIP / Staff / Disability / Medical Priority
  - Priority 3: Standard Commercial & Private Vehicles
Lower numerical rank value = higher processing precedence.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""


class PriorityVehicleQueue:
    def __init__(self):
        """Initialize an empty priority vehicle queue."""
        self.queue = []

    def enqueue(self, vehicle, priority=3):
        """
        Add a vehicle with an assigned priority rank into the priority queue.
        Maintains priority order (FIFO among identical priorities).
        :param vehicle: Dictionary of vehicle details.
        :param priority: Integer priority rank (1 = Highest/Emergency, 2 = VIP, 3 = Standard).
        """
        item = {
            "vehicle": vehicle,
            "priority": priority,
            "priority_label": self._get_label(priority)
        }

        # Find insertion position to maintain priority order
        inserted = False
        for i in range(len(self.queue)):
            if priority < self.queue[i]["priority"]:
                self.queue.insert(i, item)
                inserted = True
                break

        if not inserted:
            self.queue.append(item)

    def _get_label(self, priority):
        """Return human-readable label for the priority integer."""
        if priority == 1:
            return "Emergency (Priority 1)"
        elif priority == 2:
            return "VIP / Staff (Priority 2)"
        else:
            return "Standard (Priority 3)"

    def dequeue(self):
        """
        Remove and return the highest priority vehicle from front of the queue.
        :return: Vehicle dictionary if queue has items, else None.
        """
        if self.is_empty():
            print("Priority queue is empty! No vehicles to dequeue.")
            return None
        return self.queue.pop(0)["vehicle"]

    def dequeue_item(self):
        """
        Remove and return the complete item wrapper (vehicle + priority metadata).
        :return: Dict item with vehicle, priority, priority_label.
        """
        if self.is_empty():
            return None
        return self.queue.pop(0)

    def peek(self):
        """
        Inspect the highest priority vehicle without removing it.
        :return: Vehicle dictionary or None.
        """
        if self.is_empty():
            return None
        return self.queue[0]["vehicle"]

    def peek_item(self):
        """Inspect the top priority item wrapper."""
        if self.is_empty():
            return None
        return self.queue[0]

    def is_empty(self):
        """Check if priority queue has no vehicles."""
        return len(self.queue) == 0

    def size(self):
        """Return the total number of waiting vehicles across all priorities."""
        return len(self.queue)

    def display(self):
        """Display all priority waiting vehicles in order of service."""
        if self.is_empty():
            print("Priority queue is empty.")
            return

        print("\nPriority Vehicle Queue (Highest Priority to Lowest):")
        for idx, item in enumerate(self.queue, start=1):
            veh = item["vehicle"]
            rank = item["priority"]
            label = item["priority_label"]
            vnum = veh.get("vehicle_number", "N/A")
            cname = veh.get("customer_name", "N/A")
            vtype = veh.get("vehicle_type", "N/A")
            print(f" [{idx}] Rank: {rank} ({label}) | Plate: {vnum} | Owner: {cname} | Type: {vtype}")

    def get_all(self):
        """Return list of all item wrappers in the priority queue."""
        return list(self.queue)

    def remove_by_vehicle(self, vehicle_number):
        """
        Remove a vehicle by license plate from anywhere in the priority queue.
        :param vehicle_number: String vehicle plate.
        :return: Removed vehicle dictionary if found, else None.
        """
        target_plate = vehicle_number.strip().upper()
        for idx, item in enumerate(self.queue):
            if item["vehicle"].get("vehicle_number", "").strip().upper() == target_plate:
                return self.queue.pop(idx)["vehicle"]
        return None

    def clear(self):
        """Clear the priority queue."""
        self.queue.clear()
