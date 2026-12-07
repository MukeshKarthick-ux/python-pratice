                     

def next_bigger_digits(s):
    arr = list(s)
    p = len(arr) - 2

    while p >= 0 and arr[p] >= arr[p + 1]:
        p -= 1

    if p < 0:
        return None

    q = len(arr) - 1
    while arr[q] <= arr[p]:
        q -= 1

    arr[p], arr[q] = arr[q], arr[p]
    arr[p + 1:] = reversed(arr[p + 1:])
    return "".join(arr)


t = int(input())

for _ in range(t):
    s = input().strip()
    ans = next_bigger_digits(s)

    if ans is None:
        print("NO UPGRADE")
    else:
        diff = int(ans) - int(s)
        print(ans, diff)
