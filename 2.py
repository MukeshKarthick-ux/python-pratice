             

s = input().strip()

best = 0
pos = 0
cnt = 0
start = 0

for i, ch in enumerate(s):
    if ch == "0":
        if cnt == 0:
            start = i + 1
        cnt += 1

        if cnt > best:
            best = cnt
            pos = start
    else:
        cnt = 0

if best == 0:
    print("ALL LIT")
else:
    print(best, pos)
