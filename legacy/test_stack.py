"""
Unit and functional tests for ParkingOperationStack (LIFO - Last-In, First-Out).
Tests operation pushing, peeking, popping, empty stack safety, and operation undo capability.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from structure.stack import ParkingOperationStack


def run_tests():
    print("=" * 70)
    print("       TESTING PARKING OPERATION STACK (LIFO UNDO HISTORY)")
    print("=" * 70)

    # 1. Initialize empty stack
    op_stack = ParkingOperationStack()
    assert op_stack.is_empty() is True, "New stack must be empty"
    assert op_stack.size() == 0, "Initial stack size must be 0"

    # 2. Test empty stack safety
    print("\n1. Testing safety on empty stack pop & peek:")
    empty_pop = op_stack.pop()
    assert empty_pop is None, "Popping empty stack must return None without raising exception"
    empty_peek = op_stack.peek()
    assert empty_peek is None, "Peeking empty stack must return None"

    # 3. Push parking actions
    print("\n2. Pushing 3 parking operations onto the stack:")
    act1 = {
        "action_type": "ALLOCATE_SLOT",
        "parking_id": 1001,
        "slot_id": "A-01",
        "description": "Parked GJ-01-AB-1234 in Slot A-01"
    }
    act2 = {
        "action_type": "ALLOCATE_SLOT",
        "parking_id": 1002,
        "slot_id": "B-03",
        "description": "Parked GJ-27-XY-9081 in Slot B-03"
    }
    act3 = {
        "action_type": "VEHICLE_EXIT",
        "parking_id": 1001,
        "slot_id": "A-01",
        "description": "Vehicle exited Slot A-01, paid Rs. 40.00"
    }

    op_stack.push(act1)
    op_stack.push(act2)
    op_stack.push(act3)

    assert op_stack.size() == 3, "Stack size should be 3"
    assert op_stack.is_empty() is False, "Stack should not be empty"

    # 4. Display stack
    print("\n3. Displaying Stack contents (Top to Bottom):")
    op_stack.display()

    # 5. Peek top action
    print("\n4. Peeking at Top Action without removing:")
    top_act = op_stack.peek()
    print("   Top action:", top_act["description"])
    assert top_act["action_type"] == "VEHICLE_EXIT", "Top action must be act3 (VEHICLE_EXIT)"
    assert top_act["parking_id"] == 1001
    assert op_stack.size() == 3, "Peek must not alter stack size"

    # 6. Pop top action (LIFO)
    print("\n5. Popping Top Action (Undo latest operation):")
    popped1 = op_stack.pop()
    print("   Popped action:", popped1["description"])
    assert popped1["action_type"] == "VEHICLE_EXIT", "LIFO pop must return the most recent action"
    assert op_stack.size() == 2, "Stack size should decrease to 2"

    # 7. Pop second action
    popped2 = op_stack.pop()
    assert popped2["parking_id"] == 1002, "Next pop should return act2"
    assert op_stack.size() == 1, "Stack size should be 1"

    # 8. Pop last action
    popped3 = op_stack.pop()
    assert popped3["parking_id"] == 1001 and popped3["action_type"] == "ALLOCATE_SLOT"
    assert op_stack.is_empty() is True, "Stack should now be completely empty"

    print("\n" + "=" * 70)
    print("       ALL OPERATION STACK TESTS PASSED SUCCESSFULLY! (8/8)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
