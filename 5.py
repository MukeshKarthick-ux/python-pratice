              

balls = input().split()

tot = 0
wk = 0
runs = 0
cnt = 0
over = 1

for b in balls:
    if b == "Wd" or b == "Nb":
        runs += 1
        tot += 1
    elif b == "W":
        wk += 1
        cnt += 1
    else:
        r = int(b)
        runs += r
        tot += r
        cnt += 1

    if cnt == 6:
        print(f"Over {over}: {runs} runs, Score {tot}/{wk}")
        over += 1
        runs = 0
        cnt = 0

if cnt > 0:
    print(f"Over {over} ({cnt} balls): {runs} runs, Score {tot}/{wk}")
