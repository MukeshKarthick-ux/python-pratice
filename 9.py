                  

n = int(input())
arr = list(map(int, input().split()))

seen = set()
proxy = 0

for r in arr:
    if r < 1 or r > n or r in seen:
        proxy += 1
    else:
        seen.add(r)

miss = [str(r) for r in range(1, n + 1) if r not in seen]

if miss:
    print("Absent:", " ".join(miss))
else:
    print("Absent: none")

print("Proxy:", proxy)
