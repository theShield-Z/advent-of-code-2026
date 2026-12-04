
ORDER = "roygbv"
LONGEST = "rvbgyo"
SIZE = len(ORDER)


def distance(cur, nxt):
    d = (ORDER.index(nxt) - ORDER.index(cur)) % SIZE
    return d if d != 0 else 6


# Part 1.

with open("input.txt", 'r') as f:
    txt = f.read()
    print(distance('r', txt[0]) + sum(list(map(distance, txt, txt[1:]))))


# Part 2.

with open("input.txt", 'r') as f:
    txt = sorted(f.read(), key=lambda x: LONGEST.index(x))
    print(distance('r', txt[0]) + sum(list(map(distance, txt, txt[1:]))))
