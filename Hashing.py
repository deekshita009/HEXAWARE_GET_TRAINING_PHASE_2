class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]
    def hash_function(self, key):
        return key % self.size
    def insert(self, key, value):
        index = self.hash_function(key)
        self.table[index].append((key, value))
    def search(self, key):
        index = self.hash_function(key)
        for sorted_key, value in self.table[index]:
            if sorted_key == key:
                return value
        return None
# ht = HashTable(10)
# ht.insert(101,"Amit")
# ht.insert(102,"Bhagya")
# ht.insert(111,"Chetna")
 
# print(ht.search(101))
# print(ht.search(111))

#dictionary and sets are python's in built hash based data structures
# dict = {101:"Priya", 102:"Riya", 103:"Hema"}
# settt = {101, 102, 103, 104}

# import time
# learner_dict = {i:f"Learner-{i}" for i in range(10000)}
# start = time.perf_counter()
# learner_dict.get(9999)
# end = time.perf_counter()

# print("Lookup time: ", end-start)


duplicates = []
def insert():
    learners = dict()
    dup = set()
    n = int(input())
    while n > 0:
        id = int(input())
        name = input()
        length = len(dup)
        dup.add(id)
        if(length == len(dup)):
            duplicates.append((id, name))
        else:
            learners[id] = name
        n -= 1

    print(learners)
    print(duplicates)
    return learners
            
def search(learners, id):
    if id in learners:
        print(learners[id])
    else:
        print(f"Learner with id {id} is not found")

def update(learners, id, name):
    learners[id] = name
    return learners

learners = insert()
search()