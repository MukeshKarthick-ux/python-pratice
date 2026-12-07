                     

n = int(input())
arr = list(map(int, input().split()))

tot = sum(arr)

if tot % n != 0:
    print(-1)
else:
    avg = tot // n
    bal = 0
    moves = 0

    for p in arr[:-1]:
        bal += p - avg
        moves += abs(bal)

    print(moves)
