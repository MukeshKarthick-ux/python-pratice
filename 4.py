                     

s = input().strip()
d, m = map(int, s.split("/"))

days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
week = ["Thursday", "Friday", "Saturday", "Sunday",
            "Monday", "Tuesday", "Wednesday"]

if m < 1 or m > 12 or d < 1 or d > days[m - 1]:
    print("Invalid Date")
else:
    num = d + sum(days[:m - 1])
    day = week[(num - 1) % 7]

    if day in ("Saturday", "Sunday"):
        res = "Holiday"
    else:
        res = "Working"

    print(day, "Day", num, res)
