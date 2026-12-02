import argparse
from collections import defaultdict

WAYPOINTS = "roygbv"
START = "r"

def solve(file_input):
    program = file_input[0]

    waypoints_map = defaultdict(int)
    for i, waypoint in enumerate(WAYPOINTS):
        waypoints_map[waypoint] = i


    def total_distance(program):
        curr, total_distance = START, 0
        for instruction in program:
            total_distance += (waypoints_map[instruction] - waypoints_map[curr]) % len(WAYPOINTS)
            if curr == instruction:
                total_distance += len(WAYPOINTS)
            
            curr = instruction
        return total_distance
        
    waypoints_map[START] = len(waypoints_map)
    longest_program = sorted(program, key=lambda i: waypoints_map[i], reverse=True)

    part1, part2 = total_distance(program), total_distance(longest_program)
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
