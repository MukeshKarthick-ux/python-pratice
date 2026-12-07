                  

bal = int(input())
n = int(input())

done = 0
blocked = 0
spent = 0

for trip in range(1, n + 1):
    a, b, h = map(int, input().split())
    dist = abs(b - a)
    fare = 10 + 2 * dist

    if 8 <= h <= 10 or 17 <= h <= 19:
        fare += 5

    if bal >= fare:
        bal -= fare
        spent += fare
        done += 1
        print(f"Trip {trip}: {fare} | Balance {bal}")
    else:
        blocked += 1
        print(f"Trip {trip}: BLOCKED (need {fare}, have {bal})")

print(f"Done {done}, Blocked {blocked}, Spent {spent}")
