class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
first = Node(20)
second = Node(30)
third = Node(40)
first.next = second
second.next = third
curr = first
while(curr != None):
    print(curr.data)
    curr = curr.next