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