"""
BinarySearchTree Implementation.
Used for indexing and fast logarithmic search (O(log n)) of parking records by unique Parking ID.
Supports: Insertion, Search with Path & Comparison Tracking, Deletion, and Inorder/Preorder/Postorder traversals.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
"""


class BSTNode:
    def __init__(self, parking_id, record=None):
        """
        Initialize a node in the Binary Search Tree.
        :param parking_id: Integer unique parking ID (search key).
        :param record: Dictionary containing full parking session details.
        """
        self.parking_id = int(parking_id)
        self.record = record
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        """Initialize an empty Binary Search Tree."""
        self.root = None

    def insert(self, parking_id, record=None):
        """
        Insert a new parking ID and its record into the BST.
        :param parking_id: Integer key.
        :param record: Optional record dictionary.
        """
        key = int(parking_id)
        if self.root is None:
            self.root = BSTNode(key, record)
        else:
            self._insert_recursive(self.root, key, record)

    def _insert_recursive(self, current, key, record):
        if key < current.parking_id:
            if current.left is None:
                current.left = BSTNode(key, record)
            else:
                self._insert_recursive(current.left, key, record)
        elif key > current.parking_id:
            if current.right is None:
                current.right = BSTNode(key, record)
            else:
                self._insert_recursive(current.right, key, record)
        else:
            # Duplicate key: update record
            current.record = record

    def search(self, parking_id):
        """
        Search for a record by parking ID.
        :param parking_id: Integer key.
        :return: (BSTNode or None, comparisons_count, path_list)
        """
        key = int(parking_id)
        return self._search_recursive(self.root, key, steps=0, path=[])

    def _search_recursive(self, current, key, steps, path):
        if current is None:
            return None, steps, path

        steps += 1
        path.append(current.parking_id)

        if key == current.parking_id:
            return current, steps, path
        elif key < current.parking_id:
            return self._search_recursive(current.left, key, steps, path)
        else:
            return self._search_recursive(current.right, key, steps, path)

    def search_with_path(self, parking_id):
        """Alias for search returning (node, comparisons_count, path)."""
        return self.search(parking_id)

    def delete(self, parking_id):
        """
        Delete a parking record node by parking ID.
        Handles nodes with 0, 1, or 2 children (using inorder successor).
        :param parking_id: Integer key to remove.
        :return: True if deleted, False if not found.
        """
        key = int(parking_id)
        node, _, _ = self.search(key)
        if node is None:
            return False

        self.root = self._delete_recursive(self.root, key)
        return True

    def _delete_recursive(self, current, key):
        if current is None:
            return None

        if key < current.parking_id:
            current.left = self._delete_recursive(current.left, key)
        elif key > current.parking_id:
            current.right = self._delete_recursive(current.right, key)
        else:
            # Node to delete found

            # Case 1: Leaf node (no children)
            if current.left is None and current.right is None:
                return None

            # Case 2: One child (right child only)
            if current.left is None:
                return current.right

            # Case 3: One child (left child only)
            if current.right is None:
                return current.left

            # Case 4: Two children
            # Find inorder successor (smallest in right subtree)
            successor = self._min_value_node(current.right)
            current.parking_id = successor.parking_id
            current.record = successor.record
            # Delete the successor from right subtree
            current.right = self._delete_recursive(current.right, successor.parking_id)

        return current

    def _min_value_node(self, node):
        """Find the node with the minimum key value in a subtree."""
        current = node
        while current.left is not None:
            current = current.left
        return current

    def inorder(self):
        """
        Perform Inorder Traversal (Left, Root, Right).
        Returns parking records in ascending sorted order of parking ID.
        :return: List of record dictionaries or keys.
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, current, result):
        if current is not None:
            self._inorder_recursive(current.left, result)
            result.append(current.record if current.record else current.parking_id)
            self._inorder_recursive(current.right, result)

    def preorder(self):
        """
        Perform Preorder Traversal (Root, Left, Right).
        :return: List of parking IDs.
        """
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, current, result):
        if current is not None:
            result.append(current.parking_id)
            self._preorder_recursive(current.left, result)
            self._preorder_recursive(current.right, result)

    def postorder(self):
        """
        Perform Postorder Traversal (Left, Right, Root).
        :return: List of parking IDs.
        """
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, current, result):
        if current is not None:
            self._postorder_recursive(current.left, result)
            self._postorder_recursive(current.right, result)
            result.append(current.parking_id)

    def display_inorder(self):
        """Print all records in the BST in sorted order of parking ID."""
        records = self.inorder()
        if not records:
            print("Binary Search Tree is empty.")
            return

        print("\nParking Records in BST (Inorder Traversal - Sorted by Parking ID):")
        for rec in records:
            if isinstance(rec, dict):
                pid = rec.get("parking_id")
                vnum = rec.get("vehicle_number", "N/A")
                slot = rec.get("slot_id", "N/A")
                cname = rec.get("customer_name", "N/A")
                print(f"  [ID #{pid}] Vehicle: {vnum} | Slot: {slot} | Driver: {cname}")
            else:
                print(f"  [ID #{rec}]")

    def count(self):
        """Return the total number of nodes in the BST."""
        return self._count_nodes(self.root)

    def _count_nodes(self, current):
        if current is None:
            return 0
        return 1 + self._count_nodes(current.left) + self._count_nodes(current.right)

    def clear(self):
        """Clear all nodes from the BST."""
        self.root = None
