#Q27
list_of_tuples = [(1, 'a'), (2, 'b'), (3, 'c')]
nums, chars = zip(*list_of_tuples)
print(list(nums))
print(list(chars))