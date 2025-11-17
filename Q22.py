nested_tuple = ((1, 2), (3, 4), (5, 6))
flat_tuple = tuple(item for sub in nested_tuple for item in sub)
print(flat_tuple)
