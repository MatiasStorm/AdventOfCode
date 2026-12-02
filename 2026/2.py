#!python3
with open("2.txt", "r") as file:
    PROGRAM = file.read().strip()

pattern = "roygbv"

DISTANCES = {}

for i in range(6):
    for j in range(i + 1, 7 + i):
        frm = pattern[i]
        to = (pattern + pattern)[j]
        DISTANCES[f"{frm}{to}"] = j - i


def get_distance(prg):
    dist = 0
    prev_pos = "r"
    for pos in prg:
        dist = dist + DISTANCES[f"{prev_pos}{pos}"]
        prev_pos = pos
    return dist


print("Part 1:", get_distance(PROGRAM))
print("Part 2:", get_distance(
    "".join(
        sorted(
            PROGRAM,
            key=lambda x:  [pattern[0], *pattern[::-1]].index(x)
        )
    )
))
