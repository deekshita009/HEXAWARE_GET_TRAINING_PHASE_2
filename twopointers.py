#problem A
scores = [10,20,30,40,50,60]
target = 70
def twosum(socres, target):
    res = []
    indx = dict()
    for i in range(len(scores)):
        if target - scores[i] in indx:
            res.append((target-scores[i], scores[i]))
        indx[scores[i]] = i
    return res
#res = twosum(scores, target)
#print(res)

#problem B
ids = [101,101,102,102,103,103]
def unique_id(id):
    if id == []:
        return []
    uni = []
    left = 0
    right = left + 1
    while left < len(id) and right < len(id):
        if id[left] == id[right]:
            right += 1
        elif id[left] < id[right]:
            uni.append(id[left])
            left = right
            right += 1
    if uni == [] or id[-1] != uni[-1]:
        uni.append(id[-1])
    return uni
print(unique_id(ids))