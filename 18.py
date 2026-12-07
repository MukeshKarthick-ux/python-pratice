                   

def to_minutes(s):
    h, m = map(int, s.split(":"))
    return h * 60 + m


n = int(input())
cars = {}
tot = 0

for _ in range(n):
    act, car, s = input().split()
    now = to_minutes(s)

    if act == "IN":
        if car not in cars:
            cars[car] = now
    else:
        if car not in cars:
            print(car, "NOT FOUND")
        else:
            mins = now - cars.pop(car)
            hrs = (mins + 59) // 60
            fee = 20 if hrs <= 1 else 20 + (hrs - 1) * 10
            tot += fee
            print(f"{car} paid {fee} for {mins} min")

print("Still inside:", len(cars))
print("Collected:", tot)
