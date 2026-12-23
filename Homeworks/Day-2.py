#assignment 1
class Node:
    def __init__(self, value):
        self.left = None
        self.val = value
        self.right = None

def insert(root, data):
    if root is None:
        return Node(data)
    elif data < root.val:
        root.left =  insert(root.left, data)
    else:
        root.right = insert(root.right, data)
    return root

def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.val, end = "->")
    inorder(root.right)

def preorder(root):
    if root is None:
        return
    print(root.val, end = "->")
    preorder(root.left)
    preorder(root.right)

def postorder(root):
    if root is None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val, end = "->")

def search(root, value):
    if root is None:
        return None
    elif root.val == value:
        return root
    elif value < root.val:
        return search(root.left, value)
    else:
        return search(root.right, value)

root = None
n = int(input())
while n > 0:
    inpt = int(input())
    root = insert(root, inpt)
    n -= 1
print("Traversal in tree: ")
inorder(root)
preorder(root)
postorder(root)
print(search(root, 5))
    


#assignment 2
def hashing():
    learner_ids = [101, 102, 103, 104, 102, 105, 103, 106]
    def find_dup(learner_id):
        uniq = set()
        dup = set()
        for i in learner_id:
            length = len(uniq)
            uniq.add(i)
            if(length == len(uniq)):
                dup.add(i)
        return dup

    def create_dict():
        learners = dict()
        n = int(input("Enter no of students: "))
        while n > 0:
            id = int(input())
            learners[id] = input()
            n -= 1
        return learners
    
    def search(learners, id):
        return learners[id]
    
    def update(learners, id, name):
        learners[id] = name
        return learners
    
    print(find_dup(learner_ids))
    learners = create_dict()
    print("Dictionary: ", learners)
    print("The student with id 101: ", end="")
    print(search(learners, 101))
    print("After updations: ")
    print(update(learners, 101, "Hema"))
#hashing()

#assignment 4
scores = [10, 20, 30, 40, 50, 60, 70]
def two_sum(scores, target):
    left = 0
    right = len(scores) - 1
    while left <= right:
        if scores[left] + scores[right] == target:
            return (left, right)
        elif scores[left] + scores[right] < target:
            left += 1
        else:
            right -= 1
    return (0, 0)
#print(two_sum(scores, 90))

#assignment 5
attendance = [80, 90, 70, 85, 95, 75, 100]
k = 3
def max_att_per(attendance, k):
    if len(attendance) <= k:
        return (sum(attendance) / 300) * 100
    percent = []
    total = sum(attendance[:k])
    per = ((total / 300) * 100)
    maxi = per
    percent.append((total / 300) * 100)
    for i in range(k, len(attendance)):
        total = total - attendance[i-k] + attendance[i]
        per = ((total / 300) * 100)
        percent.append((total / 300) * 100)
        maxi = max(maxi, per)
    print(percent)
    return maxi
#print(max_att_per(attendance, k))


#duplicates
enrollments = [
    (101, "Python"),
    (102, "Java"),
    (103, "Python"),
    (101, "Python"),
    (104, "SQL"),
    (102, "Java"),
    (105, "Python")
]

