t = (1, 2, 2, 3, 4, 4, 4)
repeats = set([x for x in t if t.count(x) > 1])
print(tuple(repeats))
