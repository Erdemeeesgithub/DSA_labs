from BinarySearchTree import BinarySearchTree


def restore_bst(prefix_lst):
    bst = BinarySearchTree()
    pos = [0]    

    def build(low, high):
        if pos[0] == len(prefix_lst):
            return None
        value = prefix_lst[pos[0]]
        if value < low or value > high:
            return None
        pos[0] += 1
        node = BinarySearchTree.Node(value)
        node.left = build(low, value)
        if node.left is not None:
            node.left.parent = node
        node.right = build(value, high)
        if node.right is not None:
            node.right.parent = node
        return node

    bst.root = build(float('-inf'), float('inf'))
    bst.n = len(prefix_lst)
    return bst