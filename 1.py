                

cap = int(input())
n = int(input())
wt = list(map(int, input().split()))

cnt = 0
tot = 0

for w in wt:
    if tot + w > cap:
        break
    tot += w
    cnt += 1

left = n - cnt

if left == 0:
    print("ALL IN", tot)
else:
    print(cnt, tot, "WAITING", left)
