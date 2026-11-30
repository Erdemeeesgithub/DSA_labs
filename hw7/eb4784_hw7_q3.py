def is_height_balanced(bin_tree):
    def helper(root):
        if root is None:
            return (0, True)
        left_h, left_ok = helper(root.left)
        right_h, right_ok = helper(root.right)
        height = 1 + max(left_h, right_h)
        ok = left_ok and right_ok and abs(left_h - right_h) <= 1
        return (height, ok)

    return helper(bin_tree.root)[1]