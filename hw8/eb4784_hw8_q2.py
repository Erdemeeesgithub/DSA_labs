import BinarySearchTree as bst

def create_chain_bst(n):
    tree = bst.BinarySearchTree()
    
    for i in range(1, n + 1):
        tree.insert(i)
    
    return tree

def add_items(bst, low, high):
    if low > high:
        return
    
    mid = (low + high) // 2
    bst.insert(mid)
    
    add_items(bst, low, mid - 1)
    add_items(bst, mid + 1, high)
    

def create_complete_bst(n):
    binst = bst.BinarySearchTree()
    add_items(binst, 1, n)
    return binst

