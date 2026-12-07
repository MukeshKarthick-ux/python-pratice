                  

msg = input().rstrip("\n")

keys = {
    "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
    "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
}

codes = {}
for k, letters in keys.items():
    for pos, ch in enumerate(letters, start=1):
        codes[ch] = k * pos

codes[" "] = "0"

out = []
secs = 0
prev = ""

for char in msg.lower():
    code = codes[char]
    out.append(code)
    secs += len(code)

    cur = code[0]
    if prev == cur and cur != "0":
        secs += 2
    prev = cur

print(" ".join(out))
print(secs)
