def find_min_abs_difference(bst):
    def helper(root):
        smallest = root.data
        largest = root.data
        best = float('inf')
        if root.left is not None:
            l_min, l_max, l_best = helper(root.left)
            smallest = l_min
            best = min(best, l_best, root.data - l_max)
        if root.right is not None:
            r_min, r_max, r_best = helper(root.right)
            largest = r_max
            best = min(best, r_best, r_min - root.data)
        return (smallest, largest, best)

    return helper(bst.root)[2]