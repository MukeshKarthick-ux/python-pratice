                      

menu = {
    "T": ("Tea", 10),
    "C": ("Coffee", 15),
    "S": ("Samosa", 12),
    "V": ("Vada", 8),
    "P": ("Puff", 20)
}

qty = {c: 0 for c in menu}
bad = 0

for c in input().split():
    c = c.upper()
    if c in menu:
        qty[c] += 1
    else:
        bad += 1

tot = 0

for c, (name, price) in menu.items():
    cnt = qty[c]
    if cnt > 0:
        amt = cnt * price
        tot += amt
        print(f"{name} x {cnt} = {amt}")

print("Invalid codes:", bad)
print("Total:", tot)
