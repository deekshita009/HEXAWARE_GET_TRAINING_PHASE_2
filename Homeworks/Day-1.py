#problem 1
learners = [
    {"id": 101, "name": "Amit", "course": "Python"},
    {"id": 102, "name": "Neha", "course": "Java"},
    {"id": 103, "name": "Raj", "course": "Python"},
    {"id": 104, "name": "Priya", "course": "SQL"},
    {"id": 105, "name": "Karan", "course": "Python"}
]
def search_course(learners, target):
    students = []
    for stud in learners:
        if stud["course"] == target:
            students.append(stud["name"])
    return students
#print(search_course(learners, "SQL"))

#problem 2
learners = [
    {"id": 101, "name": "Amit", "score": 75},
    {"id": 102, "name": "Neha", "score": 92},
    {"id": 103, "name": "Raj", "score": 68},
    {"id": 104, "name": "Priya", "score": 85},
    {"id": 105, "name": "Karan", "score": 92}
]
def sort_by_score(learners):
    for i in range(1, len(learners)):
        key = learners[i]["score"]
        j = i - 1
        while j >= 0 and learners[j]["score"] < key:
            learners[j+1]["score"] = learners[j]["score"]
            j -= 1
        learners[j+1]["score"] = key
    return learners[0]["score"]
#print(sort_by_score(learners))

#problem 4
attendance = [
    {"id": 101, "name": "Amit", "present": 18, "total": 20},
    {"id": 102, "name": "Neha", "present": 15, "total": 0},
    {"id": 103, "name": "Raj", "present": 20, "total": 20},
    {"id": 104, "name": "Priya", "present": 12, "total": 20}
]
def attendance_percentage(attendance):
    for stud in attendance:
        try:
            percent = (stud["present"] / stud["total"]) * 100
            print(stud["name"],": ", percent)
        except ZeroDivisionError:
            print(stud["name"],": Total classess is zero, percentage cannot be calculated")
#attendance_percentage(attendance)

#problem 5
learners = [
    {"id": 101, "name": "Amit", "score": 75},
    {"id": 102, "name": "Neha", "score": 92},
    {"id": 103, "name": "Raj", "score": 68},
    {"id": 104, "name": "Priya", "score": 85},
    {"id": 105, "name": "Karan", "score": 88}
]
def find_top_two(learners):
    if len(learners) == 0:
        print("No data found")
    elif len(learners) == 1:
        print("only one score: ",learners[0]["score"])
    else:
        min = learners[0]["score"]
        max = learners[0]["score"]
        for i in range(1, len(learners)):
            if learners[i]["score"] > max:
                min = max
                max = learners[i]["score"]
            elif learners[i]["score"] > min:
                min = learners[i]["score"]
        print("First largest: ",max, "Second largest: ",min)
#find_top_two(learners)

enrollments = [
    (101, "Python"),
    (102, "Java"),
    (103, "Python"),
    (101, "Python"),
    (104, "SQL"),
    (102, "Java"),
    (105, "Python")
]

enroll = dict()
course = set()
for id, c in enrollments:
    if id in enroll and enroll[id] == c:
        print((id, c))
    else:
        enroll[id] = c 
