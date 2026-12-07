                     

r, s = map(int, input().split())
n = int(input())

hall = [["." for _ in range(s)] for _ in range(r)]

for _ in range(n):
    cmd = input().split()

    if cmd[0] == "BOOK":
        row = cmd[1]
        start = int(cmd[2])
        cnt = int(cmd[3])
        ri = ord(row) - ord("A")
        st = start - 1
        end = st + cnt

        if (0 <= ri < r and st >= 0 and end <= s
                and all(hall[ri][i] == "." for i in range(st, end))):
            for i in range(st, end):
                hall[ri][i] = "X"
            print(f"BOOKED {row}{start} to {row}{start + cnt - 1}")
        else:
            print("FAILED")

    elif cmd[0] == "BEST":
        cnt = int(cmd[1])
        ok = False

        for ri in range(r):
            for st in range(s - cnt + 1):
                end = st + cnt

                if all(hall[ri][i] == "." for i in range(st, end)):
                    for i in range(st, end):
                        hall[ri][i] = "X"

                    row = chr(ord("A") + ri)
                    print(f"BEST {row}{st + 1} to {row}{end}")
                    ok = True
                    break

            if ok:
                break

        if not ok:
            print("HOUSEFULL")

for ri, row in enumerate(hall):
    print(chr(ord("A") + ri), "".join(row))
