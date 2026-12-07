                   

n = int(input())
tot = 0

for _ in range(n):
    name, start, end = input().split()
    start = int(start)
    end = int(end)

    if end < start:
        print(f"{name}: INVALID")
        continue

    days = end - start
    fine = 0

    if days > 14:
        band = min(days, 21) - 14
        fine += band * 2

    if days > 21:
        fine += (days - 21) * 5

    fine = min(fine, 100)
    tot += fine
    print(f"{name}: {days} days, fine {fine}")

print("Collected:", tot)
