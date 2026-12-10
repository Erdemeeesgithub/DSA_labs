class BinarySearchTree:
    """A binary search tree of comparable values."""

    class Node:
        def __init__(self, data):
            self.data = data
            self.parent = None
            self.left = None
            self.right = None

        def num_children(self):
            count = 0
            if (self.left is not None):
                count += 1
            if (self.right is not None):
                count += 1
            return count

        def disconnect(self):
            self.data = None
            self.parent = None
            self.left = None
            self.right = None


    def __init__(self):
        self.root = None
        self.n = 0

    def __len__(self):
        return self.n

    def is_empty(self):
        return len(self) == 0


    # returns node with data, or None if not found
    def find_node(self, data):
        curr = self.root
        while (curr is not None):
            if (curr.data == data):
                return curr
            elif (curr.data > data):
                curr = curr.left
            else:  # (curr.data < data)
                curr = curr.right
        return None


    # raises ValueError if data already in the tree
    def insert(self, data):
        new_node = BinarySearchTree.Node(data)
        if (self.is_empty()):
            self.root = new_node
            self.n = 1
        else:
            parent = None
            curr = self.root
            while (curr is not None):
                parent = curr
                if(data == curr.data):
                    raise ValueError("Duplicate data")
                elif (data < curr.data):
                    curr = curr.left
                else:
                    curr = curr.right
            if (data < parent.data):
                parent.left = new_node
            else:
                parent.right = new_node
            new_node.parent = parent
            self.n += 1
        return new_node


    # assumes node is in tree + returns data stored
    def delete_node(self, node_to_delete):
        data = node_to_delete.data
        num_children = node_to_delete.num_children()

        if (num_children == 0):
            if (node_to_delete is self.root):
                self.root = None
            else:
                parent = node_to_delete.parent
                if (node_to_delete is parent.left):
                    parent.left = None
                else:
                    parent.right = None

            node_to_delete.disconnect()
            self.n -= 1

        elif (num_children == 1):
            if (node_to_delete.left is not None):
                child = node_to_delete.left
            else:
                child = node_to_delete.right

            parent = node_to_delete.parent
            if (node_to_delete is self.root):
                self.root = child
            elif (node_to_delete is parent.left):
                parent.left = child
            else:
                parent.right = child
            child.parent = parent

            node_to_delete.disconnect()
            self.n -= 1

        else:  # num_children == 2
            max_of_left = self.subtree_max(node_to_delete.left)
            node_to_delete.data = max_of_left.data
            self.delete_node(max_of_left)

        return data

    # assumes non empty subtree
    def subtree_max(self, curr_root):
        node = curr_root
        while (node.right is not None):
            node = node.right
        return node


    def inorder(self):
        def subtree_inorder(root):
            if (root is None):
                pass
            else:
                yield from subtree_inorder(root.left)
                yield root
                yield from subtree_inorder(root.right)

        yield from subtree_inorder(self.root)


    def __iter__(self):
        for node in self.inorder():
            yield node.data





