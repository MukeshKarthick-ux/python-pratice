                

n, bud = map(int, input().split())
arr = list(map(int, input().split()))

                                                                             
freq = {0: 1}
first = {0: 0}
s = 0
cnt = 0
best = 0

for i, x in enumerate(arr, start=1):
    s += x
    need = s - bud

    if need in freq:
        cnt += freq[need]
        pos = first[need]
        best = max(best, i - pos)

    if s not in freq:
        freq[s] = 0
        first[s] = i
    freq[s] += 1

if cnt == 0:
    print("NO STREAK")
else:
    print(cnt, best)
