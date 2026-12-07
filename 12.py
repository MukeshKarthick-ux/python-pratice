                    

n = int(input())
arr = input().split()

last = {}
l = 0
pos = 0
best = 0

for r, s in enumerate(arr):
    k = s.lower()

    if k in last and last[k] >= l:
        l = last[k] + 1

    last[k] = r
    cnt = r - l + 1

    if cnt > best:
        best = cnt
        pos = l

out = arr[pos:pos + best]
print(best)
print(" ".join(out))
