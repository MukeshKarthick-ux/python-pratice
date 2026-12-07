                 

p = int(input())
n = int(input())
words = input().split()

used = set()
prev = ""
longest = ""
msg = None

for turn, w in enumerate(words, start=1):
    s = w.lower()
    why = ""

    if len(w) < 3:
        why = "TOO SHORT"
    elif turn > 1 and s[0] != prev[-1]:
        why = "WRONG START"
    elif s in used:
        why = "REPEATED"

    if why:
        pnum = (turn - 1) % p + 1
        msg = f"Player {pnum} loses at turn {turn}: {why}"
        break

    used.add(s)
    prev = s

    if len(w) > len(longest):
        longest = w

if msg:
    print(msg)
else:
    print(f"No one lost. Longest word: {longest}")
