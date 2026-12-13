from BinarySearchTree import BinarySearchTree


def create_chain_bst(n):
    bst = BinarySearchTree()
    for value in range(1, n + 1):
        bst.insert(value)
    return bst


def add_items(bst, low, high):
    if low > high:
        return
    mid = (low + high) // 2
    bst.insert(mid)              
    add_items(bst, low, mid - 1)  
    add_items(bst, mid + 1, high) 


def create_complete_bst(n):
    bst = BinarySearchTree()
    add_items(bst, 1, n)
    return bst
