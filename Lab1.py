#problem 1
learners = [
    {"id": 101, "name": "Amit", "course": "Python"},
    {"id": 102, "name": "Neha", "course": "Java"},
    {"id": 103, "name": "Raj", "course": "Python"},
    {"id": 104, "name": "Priya", "course": "SQL"}
]

def search_learner(learners, learner_id):
    for i in range(len(learners)):
       if learners[i]["id"] == learner_id:
           return learners[i]
    return "Not found"
# print("103: ", search_learner(learners, 103))
# print("105: ", search_learner(learners, 105))

#problem 2
learners = [
    {"id": 101, "name": "Amit", "score": 75},
    {"id": 102, "name": "Neha", "score": 92},
    {"id": 103, "name": "Raj", "score": 68},
    {"id": 104, "name": "Priya", "score": 85}
]
def bubble_sort(learners):
    for i in range(len(learners)-1):
        for j in range(len(learners)-1):
            if(learners[j]["score"] < learners[j+1]["score"]):
                learners[j], learners[j+1] = learners[j+1], learners[j]
    for dict in learners:
        print(dict["id"],":",dict["name"],":", dict["score"])

# bubble_sort(learners)
    
#problem 3
enrollments = [
    (101, "Python"),
    (102, "Java"),
    (103, "Python"),
    (101, "Python"),
    (104, "SQL"),
    (102, "Java")
]
def find_duplicate_enrollments(enrollments):
    course = dict()
    for i, j in enrollments:
        if j not in course:
            course[j] = set()
        l = len(course[j])
        course[j].add(i)
        if len(course[j]) == l:
            print(i, j)


find_duplicate_enrollments(enrollments)

#problem 4
attendance = [20, 18, 22, 19, 21]
def running_attendance(attendance):
    res = 0
    cumulative = []
    for i in range(len(attendance)):
        res += attendance[i]
        cumulative.append(res)
    return cumulative
#print(running_attendance(attendance))

