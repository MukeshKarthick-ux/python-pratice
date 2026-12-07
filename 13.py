                        

s = input().strip()
types = set(s)
need = len(types)

freq = {}
l = 0
best = len(s) + 1
pos = 0

for r, ch in enumerate(s):
    freq[ch] = freq.get(ch, 0) + 1

    while len(freq) == need:
        cnt = r - l + 1

        if cnt < best:
            best = cnt
            pos = l

        old = s[l]
        freq[old] -= 1
        if freq[old] == 0:
            del freq[old]
        l += 1

ans = s[pos:pos + best]
print(best, pos + 1)
print(ans)
