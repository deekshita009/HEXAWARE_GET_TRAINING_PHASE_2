arr = [2, 1, 5, 1, 3, 2] 
k = 3
def sliding_window(arr, k):
    if(len(arr) <= k):
        return sum(arr)
    maximum = sum(arr[:k])
    total = maximum
    for i in range(k, len(arr)):
        total -= arr[i-k]
        total += arr[i]
        if total > maximum:
            maximum = total
    print(maximum)
#sliding_window(arr, k)


#Problem A
arr = [20, 18, 22, 19, 21, 25, 23]
k = 3
def maximum_att(arr, k):
    if len(arr) <= k:
        return sum(arr)
    total = sum(arr[:k])
    maxi = total
    for i in range(k, len(arr)):
        total = total - arr[i-k] + arr[i]
        maxi = max(maxi, total)
    print(maxi)
#maximum_att(arr, k)

#Problem B
scores = [70, 80, 90, 60, 85, 95]
def avg_scores(scores, k):
    average = []
    if len(scores) <= k:
        return [sum(scores) / len(scores)]
    total = sum(scores[:k])
    average.append(total / k)
    for i in range(k, len(scores)):
        total = total - scores[i-k] + scores[i]
        average.append(total / k)
    print(average)
#avg_scores(scores, 3)

#problem C
attendance = [1, 1, 0, 1, 1, 1, 0, 1]
def long_streak(attendance):
    k = 0
    maxi = 0
    i = 0
    while i < len(attendance):
        if attendance[i] == 1:
            k+=1
        else:
            maxi = max(maxi, k)
            k = 0
        i += 1
    print(max(maxi, k))
long_streak(attendance)
