def yigindi(N):
    sum = 0
    for i in range(1, N+1):
        sum += i
    return sum

N = int(input("N ni kiriting: "))
print(yigindi(N))