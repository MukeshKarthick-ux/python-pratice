                     

def is_palindrome(num):
    l = 0
    r = 5

    while l < r:
        if num[l] != num[r]:
            return False
        l += 1
        r -= 1

    return True


t = int(input())

for _ in range(t):
    s = input().strip()
    cur = int(s)
    nxt = (cur + 1) % 1000000

    while True:
        val = str(nxt).zfill(6)
        if is_palindrome(val):
            break
        nxt = (nxt + 1) % 1000000

    diff = (nxt - cur) % 1000000
    print(val, diff)
