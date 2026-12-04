"""
this is insanely inefficient lmao
also the roulette language for today was objective c, but i didn't have time to
    figure that out. i might come back later in the month to try it.
"""

import numpy as np
from operator import eq

with open("input.txt", 'r') as f:
    trees = np.array([[c for c in line.strip()] for line in f])

SIZE = trees.shape[0]
part2_count = 0
part1_count = 0
for size in range(2, SIZE + 1):
    for col in range(SIZE - size + 1):
        for row in range(SIZE - size + 1):
            subarr = trees[row:row+size, col:col+size]

            maxr = row + size - 1
            maxc = col + size - 1

            for rotation in range(size - 1):
                corners = [subarr[0, rotation], 
                           subarr[rotation, size - 1],
                           subarr[size - 1 - rotation, 0],
                           subarr[size - 1, size - 1 - rotation]]
                if all(map(lambda x: eq(x, '#'), corners)):
                    part2_count += 1
                    if rotation == 0:
                        part1_count += 1

print(f"Part 1: {part1_count}")
print(f"Part 2: {part2_count}")
