"""
ParkingOperationStack Implementation (LIFO - Last-In, First-Out).
Used for tracking and undoing recent parking operations (allocations, releases, waiting list changes).
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""


class ParkingOperationStack:
    def __init__(self):
        """Initialize an empty parking operation stack."""
        self.stack = []

    def push(self, action):
        """
        Push a parking operation action onto the top of the stack.
        :param action: Dictionary containing details of the operation performed.
        """
        self.stack.append(action)

    def pop(self):
        """
        Remove and return the most recently performed action from top of the stack.
        :return: Action dictionary if stack has items, else None.
        """
        if self.is_empty():
            print("Action stack underflow! No operations available to undo.")
            return None
        return self.stack.pop()

    def peek(self):
        """
        Look at the top action without removing it.
        :return: Action dictionary if stack has items, else None.
        """
        if self.is_empty():
            return None
        return self.stack[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self.stack) == 0

    def size(self):
        """Return the number of actions currently stored in the stack."""
        return len(self.stack)

    def display(self):
        """Display all recorded actions from most recent (Top) to oldest."""
        if self.is_empty():
            print("Operation stack is empty.")
            return

        print("\nParking Operation History Stack (Top to Bottom):")
        for idx, act in enumerate(reversed(self.stack), start=1):
            act_type = act.get("action_type", "OPERATION")
            pid = act.get("parking_id", "N/A")
            slot = act.get("slot_id", "N/A")
            desc = act.get("description", "No description")
            print(f" [{idx}] TYPE: {act_type} | Parking ID: {pid} | Slot: {slot} | {desc}")

    def clear(self):
        """Clear all actions from the stack."""
        self.stack.clear()

    def get_all(self):
        """Return a list of all actions in the stack from top to bottom."""
        return list(reversed(self.stack))
