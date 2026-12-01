#!python3
from functools import reduce

with open("1.txt", "r") as file:
    data = file.read().strip().split("\n")

sortable = []
for i in set(data):
    occurences = data.count(i)
    sortable.append((occurences, int(i)))

sorted_ids = sorted(sortable, key = lambda x: x[0])

print("Part 1: ", reduce(lambda x,y: x * y, [x[1] for x in sorted_ids[len(sorted_ids)-3:] ]) )
print("Part 2: ", reduce(lambda x,y: x * y, [x[1] for x in sorted_ids[:3] ]) )
