learners = [
    {"id": 101, "name": "Amit", "score": 85},
    {"id": 102, "name": "Bhavi", "score": 72},
    {"id": 103, "name": "Ravi", "score": 90},
    {"id": 104, "name": "Neha", "score": 65},
    {"id": 105, "name": "Karan", "score": 85}
]
def search(target):
    for i in learners:
        if i["id"] == target:
            return "Is Found"
    return "Not Found"
#print(search(106))

def sort_by_score(learners):
    for i in range(1, len(learners)):
        key = learners[i]
        j = i - 1
        while j >= 0 and key['score'] > learners[j]['score']:
            learners[j+1] = learners[j]
            j-=1
        learners[j+1] = key
    print(learners)

#sort_by_score(learners)

def dup_scores(learners):
    dup = []
    uniq = set()
    for i in learners:
        size = len(uniq)
        uniq.add(i['score'])
        if size == len(uniq):
            dup.append(i['score'])
            print(i['score'])
#dup_scores(learners)

def avg_Score(learners):
    sum = 0
    for i in learners:
        sum += i['score']
    return (sum / (len(learners)))

#print(avg_Score(learners))
