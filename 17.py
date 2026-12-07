                         

n = int(input())
top = ""
best = -1

for _ in range(n):
    arr = input().split()
    name = arr[0]
    marks = list(map(int, arr[1:]))

    fails = [i for i, m in enumerate(marks) if m < 35]
    grace = False

    if len(fails) == 1:
        i = fails[0]
        if marks[i] >= 30:
            marks[i] = 35
            grace = True

    tot = sum(marks)
    ok = all(m >= 35 for m in marks)

    if ok:
        res = "PASS (Grace)" if grace else "PASS"
        if tot > best:
            best = tot
            top = name
    else:
        res = "FAIL"

    print(f"{name}: Total {tot}, {res}")

if top:
    print("Topper:", top)
else:
    print("Topper: none")
