s = input().strip()

found = False

for ch in s:
    if s.count(ch) == 1:
        print(ch)
        found = True
        break

if not found:
    print(-1)