def min_and_max(bin_tree):
    def subtree_min_and_max(root):
        if root.left is None and root.right is None:
            return (root.data, root.data)
        cur_min = root.data
        cur_max = root.data
        if root.left is not None:
            left_min, left_max = subtree_min_and_max(root.left)
            cur_min = min(cur_min, left_min)
            cur_max = max(cur_max, left_max)
        if root.right is not None:
            right_min, right_max = subtree_min_and_max(root.right)
            cur_min = min(cur_min, right_min)
            cur_max = max(cur_max, right_max)
        return (cur_min, cur_max)

    if bin_tree.root is None:
        raise Exception("Tree is empty")
    return subtree_min_and_max(bin_tree.root)