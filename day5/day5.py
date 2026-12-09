from typing import List, Tuple
from helpers import File
# - [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
#
# - [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
#
# - [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
#
# - [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
#
# - [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
#
# - [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

# e.g. buttons = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"], k = 3
# 0: (no buttons pushed)
# 1: [9][oct][bksp]
# 2: [9][/2][/2]
# 4: [9][/2]
# 5: [9][oct][/2]
# 8: [9][*9][bksp]
# 9: [9]
# 11: [9][oct]
# 13: [9][oct][oct]
# 36: [9][/2][*9]
# 40: [9][*9][/2]
# 49: [9][9][/2]
# 81: [9][*9]
# 89: [9][*9][1->9]
# 99: [9][9]
# 119: [9][oct][9]
# 121: [9][*9][oct]
# 143: [9][9][oct]
# 729: [9][*9][*9]
# 819: [9][*9][9]
# 891: [9][9][*9]
# 999: [9][9][9]

def parse_button(button: str) -> Tuple[str, List[str]]:
    if len(button) == 3:
        # append
        num = button[1:-1]
        return ("append", [num])
    if len(button) == 4:
        op = button[1]
        num = button[2:-1]
        return ("mult" if op == "*" else "div", [num])
    if len(button) == 5:
        return ("oct", [])
    if len(button) == 6:
        if button == "[bksp]":
            return ("bksp", [])
        f, t = button[1:2], button[-2:-1]
        return ("rep", [f, t])
    raise ValueError(f"unsupported button {button}")


def evaluate_button(button: str, curr: int) -> int:
    op, args = parse_button(button)
    match op:
        case "append":
            if curr == 0:
                return int(args[0])
            return int(str(curr) + args[0])
        case "mult":
            return curr * int(args[0])
        case "div":
            return curr // int(args[0])
        case "rep":
            f, t = args
            result = ""
            for c in str(curr):
                if c == f:
                    result += t
                else:
                    result += c
            return int(result)
        case "oct":
            return int(format(curr, "o"))
        case "bksp":
            result = str(curr)[:-1]
            if result == "":
                return 0
            return int(result)
        case _:
            raise ValueError(f"unexpected operation {op}")


def sum_every_number_k_presses(buttons: List[str], k: int) -> int:
    # Optimized solution
    # parsed = [Button(b) for b in buttons]
    visited = set()
    frontier = set([0])

    # Iterate over the number of buttons we can press
    for i in range(k):
        # Keep track of the new "frontier" of numbers that this set of presses generates
        next_frontier = set()
        # Iterate over every number that was created in the last set of presses
        for curr in frontier:
            # Iterate over every button
            for button in buttons:
                next = evaluate_button(button, curr)
                # next = button.evaluate(curr)
                # If the number generated from this press is a new number (not in the last frontier), add to the next frontier
                if next not in visited:
                    # we could probably do like a frontier = frontier.difference(vistited) or something like that too but whatever
                    next_frontier.add(next)
                    # keeping track of all numbers seen
                    visited.add(next)
        frontier = next_frontier

    # Summing as per required
    tot = 0
    for num in visited:
        tot += num
    return tot

# Part 2, we no longer restrict by k, any number of presses is allowed, we only stop when pressing a button makes the digits go past 4, that keeps the number the same
def sum_every_number_generated(buttons: List[str]) -> int:
    # parsed = [Button(b) for b in buttons]
    visited = set()
    frontier = set([0])
    while frontier:
        next_frontier = set()
        for curr in frontier:
            for button in buttons:
                next = evaluate_button(button, curr)
                if len(str(next)) > 4:
                    # in this case, next would already be in frontier so it would not be added
                    next = curr
                if next not in visited:
                    next_frontier.add(next)
                    visited.add(next)
        # print(f"frontier: {frontier}, next_frontier: {next_frontier}")
        frontier = next_frontier
    tot = 0
    for num in visited:
        tot += num
    return tot


def main():
    input_file = File("./input.txt")
    buttons = input_file.first_line().split(" ")

    sum_3_presses_opt = sum_every_number_k_presses(buttons, 3)
    sum_every_number = sum_every_number_generated(buttons)

    print(f"sum of all numbers generated from 3 presses = {sum_3_presses_opt}")
    print(f"sum of all numbers generated = {sum_every_number}")

if __name__ == "__main__":
    main()
    
