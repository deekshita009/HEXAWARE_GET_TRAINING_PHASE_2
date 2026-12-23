arr = [1,2,3,4,5,6,7,8]
target = 8
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
def binary_search(arr, target):
    low = 0
    high = len(arr)
    while(low <= high):
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        elif(arr[mid] < target):
            low = mid + 1
        else:
            high = mid - 1
res = linear_search(arr, target)
res = binary_search(arr, target)
print(("Element found at: ",res) if res != -1 else "Not found")
