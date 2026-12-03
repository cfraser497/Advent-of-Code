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

    part1, part2 = squares, 0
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
