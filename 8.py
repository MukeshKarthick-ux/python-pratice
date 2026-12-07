                 

n = int(input())
vis = list(map(int, input().split()))

best = 1
pos = 1
cnt = 1
start = 1

for i in range(1, n):
    if vis[i] > vis[i - 1]:
        cnt += 1
    else:
        cnt = 1
        start = i + 1

    if cnt > best:
        best = cnt
        pos = start

print(best, pos)
