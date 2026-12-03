#!python3
import numpy as np

with open("3.txt", "r") as file:
    DATA = [list(l.strip()) for l in file.readlines()]

def part1(data):
    squares = 0
    tree_cords = []
    for row in range(len(data)):
        for col in range(len(data[row]) - 1):
            if data[row][col] == "#":
                tree_cords.append([row, col])
                for search_col, search_row in zip(range(col + 1, len(data[row])), range(row + 1, len(data))):
                    if data[search_row][col] == "#" and data[search_row][search_col] == "#" and data[row][search_col] == "#":
                        squares = squares + 1
    return squares


def part2(data):
    tree_cords = []
    tree_cords_dict = {}
    for row in range(len(data)):
        for col in range(len(data[row])):
            tree_cords_dict[f"{row},{col}"] = 0
            if data[row][col] == "#":
                tree_cords.append([row, col])
                tree_cords_dict[f"{row},{col}"] = 1

    squares = 0

    for i in range(len(tree_cords)):
        first_corner = np.array(tree_cords[i])
        for j in range(i + 1, len(tree_cords)):
            second_corner = np.array(tree_cords[j])

            length_vector = second_corner - first_corner
            adding_vector = np.array([-length_vector[1], length_vector[0]])
            if adding_vector[0] < 0:
                continue

            third_corner = second_corner + adding_vector
            if tree_cords_dict.get(f"{third_corner[0]},{third_corner[1]}", 0) == 0:
                continue

            fourth_corner = first_corner + adding_vector
            if tree_cords_dict.get(f"{fourth_corner[0]},{fourth_corner[1]}", 0) == 0:
                continue
            squares = squares + 1
    return squares


print("Part 1:", part1(DATA))
print("Part 2:", part2(DATA))

