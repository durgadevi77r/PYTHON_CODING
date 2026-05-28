s = input()

extra = []
for i in s:
    if s.count(i) > 1 and i not in extra:
        extra.append(i)
print("".join(extra))
        
