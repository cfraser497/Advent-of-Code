import argparse
from itertools import permutations

MAX_PRESSES = 3
MAX_LENGTH = 4
EMPTY = "EMPTY"


# [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
# [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
# [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
# [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
# [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
# [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

def is_valid(value: str) -> bool:
    return len(value) <= MAX_LENGTH

def append(value: str, A: str, B: str) -> str:
    if value == "0":
        return A
    result = value + A
    return result if is_valid(result) else value

def multiply(value: str, A: str, B: str) -> str:
    result = str(int(value) * int(A))
    return result if is_valid(result) else value

def divide(value: str, A: str, B: str) -> str:
    result = str(int(value) // int(A))
    return result if is_valid(result) else value

def replace(value: str, A: str, B: str) -> str:
    result = value.replace(A, B)
    return result if is_valid(result) else value

def octal(value: str, A: str, B: str) -> str:
    result = oct(int(value))[2:]
    return result if is_valid(result) else value

def bksp(value: str, A: str, B: str) -> str:
    if len(value) == 1:
        return "0"
    result = value[:-1]
    return result if is_valid(result) else value

def parse(instruction: str):
    # Remove square brackets
    instruction = instruction[1:-1]
    if instruction.isdigit():
        return (append, instruction, EMPTY)
    if "*" == instruction[0]:
        return (multiply, instruction[1], EMPTY)
    if "/" == instruction[0]:
        return (divide, instruction[1], EMPTY)
    if "->" == instruction[1:3]:
        return (replace, instruction[0], instruction[3])
    if instruction == "oct":
        return (octal, EMPTY, EMPTY)
    if instruction == "bksp":
        return (bksp, EMPTY, EMPTY)
    raise "UKNOWN INSTRUCTION"


def solve(file_input):
    totals = set()
    permutations = []
    for i in range(len(file_input)):
        for j in range(len(file_input)):
            for k in range(len(file_input)):
                permutations.append([file_input[i], file_input[j], file_input[k]])

    for p in permutations:
        value = "0"
        for instruction in p:
            func, A, B = parse(instruction)
            value = func(value, A, B)

        totals.add(value)

    part1 = sum(map(int, list(totals)))

    # PART 2
    new_totals = list(totals)
    next_totals = []
    while len(new_totals) > 0:
        for t in new_totals:
            # Apply each button
            for button in file_input:
                func, A, B = parse(button)
                total = func(t, A, B)
                if total in totals:
                    continue
                totals.add(total)

                next_totals.append(total)
        new_totals = next_totals
        next_totals = []

    part2 = sum(map(int, list(totals)))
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
