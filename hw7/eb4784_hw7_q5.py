from LinkedBinaryTree import LinkedBinaryTree

def create_expression_tree(prefix_exp_str):
    def create_expression_tree_helper(prefix_exp, start_pos):
        token = prefix_exp[start_pos]
        if token not in '+-*/':
            return (LinkedBinaryTree.Node(int(token)), 1)
        left, left_size = create_expression_tree_helper(prefix_exp, start_pos + 1)
        right, right_size = create_expression_tree_helper(prefix_exp, start_pos + 1 + left_size)
        node = LinkedBinaryTree.Node(token, left, right)
        return (node, 1 + left_size + right_size)

    tokens = prefix_exp_str.split()
    root, size = create_expression_tree_helper(tokens, 0)
    return LinkedBinaryTree(root)


def prefix_to_postfix(prefix_exp_str):
    tree = create_expression_tree(prefix_exp_str)
    tokens = []
    for node in tree.postorder():
        tokens.append(str(node.data))
    return ' '.join(tokens)