def small_large():
    arr = [4,5,3,7,8,9,2,1]
    min = arr[0]
    max = arr[0]
    for i in range(len(arr)):
        if arr[i] < min:
            min = arr[i]
        if arr[i] > max:
            max = arr[i]
    print(min,":", max)
#small_large()

def coin_change():
    amt = 11
    coins = [1, 2, 5]
    coins.reverse()
    res = 0
    for coin in coins:
        count = amt // coin
        amt = amt % coin
        res += count
    print(res)
#coin_change()
def climbStairs():
    n = 5
    dp = [0]*(n+1)
    if n >= 1:
        dp[1] = 1
    if n >= 2:
        dp[2] = 2
    
    for i in range(3, n+1):
        dp[i] = dp[i-1]+dp[i-2]
    print(dp[n])
#climbStairs()
def getMaximumGenerated():
    n = 7
    res = [0]*(n+1)
    maxi = res[0]
    for i in range(n+1):
        if i <= 1:
            res[i] = i
            maxi = max(maxi, res[i])
            continue
        ind = i // 2
        if i % 2 == 0:
            res[i] = res[ind]
        else:
            res[i] = res[ind] + res[ind + 1]
        maxi = max(maxi, res[i])
    print(maxi)
getMaximumGenerated()
            
        