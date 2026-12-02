from enum import Enum
from collections import defaultdict


PATH = "ROYGBV"

def convert_to_instruction(waypoint):
    if waypoint is Waypoint.R:
        return "r"
    if waypoint is Waypoint.O:
        return "o"
    if waypoint is Waypoint.Y:
        return "y"
    if waypoint is Waypoint.G:
        return "g"
    if waypoint is Waypoint.B:
        return "b"
    if waypoint is Waypoint.V:
        return "v"
    raise ValueError(f"Cannot convert {waypoint}")

class Waypoint(Enum):
    R: int = 0
    O: int = 1 
    Y: int = 2
    G: int = 3
    B: int = 4
    V: int = 5

    @classmethod
    def from_instruction(cls, instruction):
        instruction = instruction.upper()
        if instruction == "R":
            return Waypoint.R
        elif instruction == "O":
            return Waypoint.O
        elif instruction == "Y":
            return Waypoint.Y
        elif instruction == "G":
            return Waypoint.G
        elif instruction == "B":
            return Waypoint.B
        elif instruction == "V":
            return Waypoint.V


"""
If instruction value is greater than current: Add the difference (this is the distance traveled to that point).
If instruction value is less than or equal to the current: Add 6 - abs(instruction - current)
"""

def get_distance(current_waypoint: Waypoint, instruction_waypoint: Waypoint):
    difference = instruction_waypoint.value - current_waypoint.value
    if difference > 0:
        return difference
    return 6 - abs(difference)


def get_total_distance(program: list[chr]):
    total = 0
    current_waypoint = Waypoint.R
    for instruction in program:
        new_waypoint = Waypoint.from_instruction(instruction)
        total += get_distance(current_waypoint, new_waypoint)
        current_waypoint = new_waypoint
    return total


def rearrange_instructions(program: list[chr]):
    # Get counts
    instruction_counts: dict[Waypoint, int] = defaultdict(int)
    for instruction in program:
        waypoint = Waypoint.from_instruction(instruction)
        instruction_counts[waypoint] += 1

    # Based on current waypoint, spam the same value until nothing remains and then pick new value
    current_waypoint = Waypoint.R
    rearranged: list[chr] = []
    while any(count > 0 for count in instruction_counts.values()):
        # print(instruction_counts)
        # print(rearranged)
        if current_waypoint not in instruction_counts or instruction_counts[current_waypoint] == 0:
            possible_waypoints = [waypoint for waypoint, count in instruction_counts.items() if count > 0]
            max_waypoint = max([
                (possible_waypoint, get_distance(current_waypoint, possible_waypoint))
                for possible_waypoint in possible_waypoints
            ], key=lambda x: x[1])[0]
            current_waypoint = max_waypoint
        rearranged.append(convert_to_instruction(current_waypoint))
        instruction_counts[current_waypoint] -= 1
    return get_total_distance(rearranged), "".join(rearranged)


def solution(lines):
    for line in lines:
        print("")
        program = list(line)
        distance = get_total_distance(program)
        print(f"Distance traveled is: {distance}")

        max_distance, max_rearranged_instruction = rearrange_instructions(program)
        print(f"New rearranged instruction is: {max_rearranged_instruction}")
        print(f"Max distance is: {max_distance}")
