           

n = int(input())
acc = {}

for _ in range(n):
    cmd = input().split()
    act = cmd[0]

    if act == "OPEN":
        name = cmd[1]
        amt = int(cmd[2])

        if name in acc or amt < 500:
            print(name, "CANNOT OPEN")
        else:
            acc[name] = amt
            print(name, "OPENED", amt)

    elif act == "DEPOSIT":
        name = cmd[1]
        amt = int(cmd[2])

        if name not in acc:
            print(name, "NO ACCOUNT")
        else:
            acc[name] += amt
            print(name, "BALANCE", acc[name])

    elif act == "WITHDRAW":
        name = cmd[1]
        amt = int(cmd[2])

        if name not in acc:
            print(name, "NO ACCOUNT")
        elif acc[name] - amt < 500:
            print(name, "INSUFFICIENT")
        else:
            acc[name] -= amt
            print(name, "BALANCE", acc[name])

    elif act == "TRANSFER":
        src = cmd[1]
        dst = cmd[2]
        amt = int(cmd[3])

        if src not in acc:
            print(src, "NO ACCOUNT")
        elif dst not in acc:
            print(dst, "NO ACCOUNT")
        elif acc[src] - amt < 500:
            print(src, "INSUFFICIENT")
        else:
            acc[src] -= amt
            acc[dst] += amt
            print(src, "SENT", amt, "TO", dst)

for name in sorted(acc):
    print(name, acc[name])
