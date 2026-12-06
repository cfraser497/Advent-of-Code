import argparse
from collections import defaultdict

UNKNOWN = '?'

def solve(file_input):
    def get_min_instructions(barcode):
        instruction_set = set(barcode)
        instruction_set.discard(UNKNOWN)

        unique_instructions = max(1, len(instruction_set))
        for num_instructions in range(unique_instructions, len(barcode) + 1):
            # Loop over each instruction and add the idx modulus to a dictionary.
            instruction_dict = defaultdict(int)
            success = True
            for i, instruction in enumerate(barcode):
                if instruction == UNKNOWN:
                    continue

                dict_index = i % num_instructions
                if dict_index in instruction_dict:
                    if instruction_dict[dict_index] == instruction:
                        continue
                    # This instruction was taken earlier in the sequence by a different instruction
                    success = False
                    break

                instruction_dict[dict_index] = instruction
            if success:
                return num_instructions

        raise "No instruction length found"

    total = 0
    for barcode in file_input:
        total += get_min_instructions(barcode)

    long_barcode = "".join(file_input)
    total_part2 = get_min_instructions(long_barcode)

    part1, part2 = total, total_part2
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
