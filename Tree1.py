class Node:
    def __init__(self, data):
        self.left = None
        self.value = data
        self.right = None
def insert(root, value):
    if root == None:
        return Node(value)
    elif value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    else:
        print("Duplicates are not allowed")
    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.value,"->", end = "")
        inorder(root.right)
print()
def preorder(root):
    if root:
        print(root.value,"->", end = "")
        preorder(root.left)
        preorder(root.right)
print()
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.value,"->", end = "")
print()
root = None
n = int(input("Enter no of nodes: "))
while n > 0:
    val = int(input())
    root = insert(root, val)
    n-= 1

inorder(root)
preorder(root)
postorder(root)

def search(root, target):
    if root is None:
        return None
    elif root.value == target:
        return root
    elif target > root.value:
        return search(root.right, target)
    else:
        return search(root.left, target)
    return None
res = search(root, 5)
if(res is None):
    print("Target not found")
else:
    print("Target found: ", res.value)