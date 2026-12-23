#solving two sum array by brute force
def prb1():
    arr = [2,7,11,15]
    target = 9
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] + arr[j] == target:
                print(arr[i] , arr[j])
def prb2():
    coins = [10, 5, 1]
    amt = 36
    for c in coins:
        count = amt // c
        amt = amt % c
        print(c,":", count)
def prb3():
    n = 5
    dp = [0]*(n+1)
    if n >= 1:
        dp[1] = 1
    print(dp[0])
    print(dp[1])
    for i in range(2, n+1):
        dp[i] = dp[i-2] + dp[i-1]
        print(dp[i])
    print("answer: ",dp[n])
prb3()

