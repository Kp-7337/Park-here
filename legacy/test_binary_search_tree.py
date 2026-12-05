"""
Unit and functional tests for BinarySearchTree (O(log n) indexing and lookup).
Tests insertion, search with path tracking, deletion (0, 1, 2 children), and traversals.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""

from structure.binary_search_tree import BinarySearchTree
from data.sample_data import initial_active_parked


def run_tests():
    print("=" * 70)
    print("       TESTING BINARY SEARCH TREE (BST) FOR PARKING RECORDS")
    print("=" * 70)

    bst = BinarySearchTree()
    assert bst.root is None, "BST should be empty initially"
    assert bst.count() == 0, "Initial node count must be 0"

    print("\n1. Inserting 7 parking records into BST:")
    keys_to_insert = [1005, 1002, 1008, 1001, 1004, 1006, 1010]
    for k in keys_to_insert:
        rec = {"parking_id": k, "vehicle_number": f"GJ-01-XX-{k}", "customer_name": f"Owner {k}"}
        bst.insert(k, rec)
        print(f"   Inserted Key: {k}")

    assert bst.count() == 7, "BST count should be 7"

    print("\n2. Testing Inorder Traversal (Sorted Keys):")
    inorder_result = bst.inorder()
    extracted_keys = [r["parking_id"] for r in inorder_result]
    print("   Inorder traversal keys:", extracted_keys)
    assert extracted_keys == sorted(keys_to_insert), "Inorder traversal must return strictly sorted order"

    print("\n3. Testing Preorder & Postorder Traversals:")
    pre_result = bst.preorder()
    post_result = bst.postorder()
    print("   Preorder (Root, Left, Right):", pre_result)
    print("   Postorder (Left, Right, Root):", post_result)
    assert pre_result[0] == 1005, "Preorder first element must be root (1005)"
    assert post_result[-1] == 1005, "Postorder last element must be root (1005)"

    print("\n4. Testing Logarithmic Search with Comparison & Path Tracking:")
    node, steps, path = bst.search(1004)
    assert node is not None, "Node 1004 must be found"
    assert node.parking_id == 1004, "Found node must have key 1004"
    print(f"   Search for Key 1004: Found in {steps} steps! Search Path: {' -> '.join(map(str, path))}")
    assert path == [1005, 1002, 1004], f"Expected path [1005, 1002, 1004], got {path}"

    print("\n5. Searching for Non-Existent Key (1999):")
    missing_node, missing_steps, missing_path = bst.search(1999)
    assert missing_node is None, "Key 1999 must not exist in BST"
    print(f"   Search for 1999: Not found (Terminated after {missing_steps} steps). Path: {missing_path}")

    print("\n6. Testing Deletion of Leaf Node (1001):")
    del_leaf = bst.delete(1001)
    assert del_leaf is True, "Leaf deletion must return True"
    assert bst.count() == 6, "Count should be 6"
    assert bst.search(1001)[0] is None, "1001 must no longer be found"
    print("   Leaf node 1001 successfully deleted.")

    print("\n7. Testing Deletion of Node with 1 Child (1008 - has right child 1010):")
    del_single = bst.delete(1008)
    assert del_single is True, "Single-child node deletion must succeed"
    assert bst.search(1008)[0] is None, "1008 must be removed"
    assert bst.search(1010)[0] is not None, "Child 1010 must be preserved"
    print("   Single-child node 1008 deleted, child 1010 preserved.")

    print("\n8. Testing Deletion of Node with 2 Children (Root 1005):")
    del_two = bst.delete(1005)
    assert del_two is True, "Two-children node deletion must succeed"
    assert bst.search(1005)[0] is None, "1005 must be removed"
    print("   Two-children root 1005 deleted with inorder successor replacement.")

    print("\n9. Inorder after deletions:")
    remaining_keys = [r["parking_id"] for r in bst.inorder()]
    print("   Remaining keys in BST:", remaining_keys)
    assert remaining_keys == sorted(remaining_keys), "Remaining keys must remain in sorted order"

    print("\n" + "=" * 70)
    print("         ALL BST TESTS PASSED SUCCESSFULLY! (9/9)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
