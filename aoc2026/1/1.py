import argparse
from collections import defaultdict

MOST_COMMON_COUNT = 3

def solve(file_input):
    ids = list(map(int, file_input))

    counts = defaultdict(int)
    for id in ids:
        counts[id] += 1

    sorted_ids = sorted(counts.items(), key=lambda k_v: k_v[1], reverse=True)

    part1 = 1
    for i in range(MOST_COMMON_COUNT):
        part1 *= sorted_ids[i][0]

    # PART 2
    part2 = 1
    n = len(sorted_ids) - 1
    for i in range(MOST_COMMON_COUNT):
        part2 *= sorted_ids[n - i][0]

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
