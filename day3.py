from itertools import combinations

g = open("las.txt").read().split()
trees = {(r, c) for r, row in enumerate(g) for c, x in enumerate(row) if x == "#"}

# 1
# count = 0
# for r, row in enumerate(g):
#     columns = [c for c, x in enumerate(row) if x == "#"]
#     for a, b in combinations(columns, 2):
#         d = b - a
#         count += (r + d, a) in trees and (r + d, b) in trees
#
# print(count)

# 2
count = 0
for r, c in trees:
    for s, d in trees:
        y, x = s - r, d - c
        if (y or x) and (s + x, d - y) in trees and (r + x, c - y) in trees:
            count += 1

print(count // 4)