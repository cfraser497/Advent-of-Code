import argparse

def solve(m):
    map_size = len(m)

    squares = 0
    for row_num, row in enumerate(m):
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                if m[row_num][i] == '#' and m[row_num][j] == '#':
                    side_length = j - i
                    bottom_row = row_num + side_length

                    if bottom_row >= map_size:
                        # The theoretical square won't fit 
                        continue
                    if m[bottom_row][i] == '#' and m[bottom_row][j] == '#':
                        squares += 1

    # PART 2
    tree_set = set()
    squares_part2 = set()
    # Add all the trees into a set
    for i in range(map_size):
        for j in range(map_size):
            if m[i][j] == '#':
                tree_set.add((i, j))

    trees = list(tree_set)
    print(trees)
    for i in range(len(tree_set)):
        for j in range(len(tree_set)):
            if i != j:
                # We have a line, we need to check the two permuatations a square can be in
                y1, x1 = trees[i]
                y2, x2 = trees[j]
                dx, dy = x2 - x1, y2 - y1
                # For example: suppose t1(2, 1) and t2(3, 3)
                # dx = 1, dy = 2
                # t3 = (x1 + dy, y1 + dx)
                x3, y3 = x1 - dy, y1 + dx
                x4, y4 = x2 - dy, y2 + dx
                # print(((x1, y1), (x2, y2), (x3, y3), (x4, y4)))
                if (y3, x3) in tree_set and (y4, x4) in tree_set:
                    tree_list = sorted([(y1, x1), (y2, x2), (y3, x3), (y4, x4)], key= lambda x: x)
                    squares_part2.add(tuple(tree_list))

                x5, y5 = x1 + dy, y1 - dx
                x6, y6 = x2 + dy, y2 - dx
                # print(((x1, y1), (x2, y2), (x5, y5), (x6, y6)))
                if (y5, x5) in tree_set and (y6, x6) in tree_set:
                    tree_list = sorted([(y1, x1), (y2, x2), (y5, x5), (y6, x6)], key=lambda x: x)
                    squares_part2.add(tuple(tree_list))

    # We must exclude every self square where all 4 points are the same, and then divide by 4 as each square is counted 4 times (once per side)
    print(squares_part2)

    part1, part2 = squares, len(list(squares_part2))
    return (part1, part2)
    

def readFile(file):
    with open(f"{file}.txt", 'r') as f:
        file_contents = f.read().split()

    return file_contents

def main():
    parser = argparse.ArgumentParser(description=f"Solve AOC Day {__file__.split('.')[0]}")
    parser.add_argument("--input", default=".txt", help="Path to input .txt file")
    args = parser.parse_args()

    file = readFile(args.input)

    ans = solve(file)

    print(ans)
    

if __name__ == "__main__":
    main()
