# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# 1. Insert into Binary Search Tree
def insert(root, data):
    if root is None:
        return Node(data)
    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)
    return root

# 2. Inorder traversal (Left, Root, Right)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

# 3. Preorder traversal (Root, Left, Right)
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

# 4. Postorder traversal (Left, Right, Root)
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")

# 5. Height of tree
def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))

# 6. Search in BST
def search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    if key < root.data:
        return search(root.left, key)
    return search(root.right, key)

# Testing
root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)

print("Inorder:", end=" ")
inorder(root)                  # Output: 20 30 40 50 60 70 80
print()

print("Preorder:", end=" ")
preorder(root)                 # Output: 50 30 20 40 70 60 80
print()

print("Postorder:", end=" ")
postorder(root)                # Output: 20 40 30 60 80 70 50
print()

print("Height:", height(root))      # Output: 3
print("Search 60:", search(root, 60))  # Output: True
print("Search 90:", search(root, 90))  # Output: False
from collections import deque

# 7. Level order traversal (BFS)
def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

# 8. Count total nodes
def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

# 9. Count leaf nodes
def count_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)

# 10. Find min and max in BST
def find_min(root):
    while root.left:
        root = root.left
    return root.data

def find_max(root):
    while root.right:
        root = root.right
    return root.data

# 11. Sum of all nodes
def sum_nodes(root):
    if root is None:
        return 0
    return root.data + sum_nodes(root.left) + sum_nodes(root.right)

# 12. Check if tree is a valid BST
def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if root is None:
        return True
    if not (low < root.data < high):
        return False
    return (is_valid_bst(root.left, low, root.data) and
            is_valid_bst(root.right, root.data, high))

# 13. Mirror (invert) a binary tree
def mirror(root):
    if root is None:
        return None
    root.left, root.right = mirror(root.right), mirror(root.left)
    return root

# Testing new functions
print("Level order:", level_order(root))      # Output: [50, 30, 70, 20, 40, 60, 80]
print("Total nodes:", count_nodes(root))      # Output: 7
print("Leaf nodes:", count_leaves(root))      # Output: 4
print("Min:", find_min(root))                 # Output: 20
print("Max:", find_max(root))                 # Output: 80
print("Sum:", sum_nodes(root))                # Output: 350
print("Valid BST:", is_valid_bst(root))       # Output: True

mirror(root)
print("Mirrored inorder:", end=" ")
inorder(root)                                 # Output: 80 70 60 50 40 30 20
print()