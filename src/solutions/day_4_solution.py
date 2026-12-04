# Get distinct characters which is your split
# Check if left instruction set will map to the right
# If it matches, the left is the smallest possible instruction set just fill in the things
# If it doesn't increment split by one.
TIE_BREAKER = "*"
BLANK = {"?", "*"}


def find_fit(illegible_instruction: str, pattern: str) -> str:
    # print(f"{illegible_instruction} | {pattern}")
    for i, char_to_match in enumerate(pattern):
        index = i % len(illegible_instruction)
        instruction = illegible_instruction[index]
        if instruction in BLANK and char_to_match in BLANK:
            continue
        elif instruction in BLANK and char_to_match not in BLANK:
            illegible_instruction = illegible_instruction[0:index] + char_to_match + illegible_instruction[index+1:]
        elif instruction not in BLANK and char_to_match in BLANK:
            continue
        elif instruction != char_to_match:
            return None
    return "".join(char if char not in BLANK else "*" for char in illegible_instruction)


def get_smallest_instructions(barcode: str) -> tuple[int, str]:
    distinct_chars = {character for character in barcode if character.isalpha()}
    divider = len(distinct_chars) if distinct_chars else 1
    found_fit = None
    while divider < len(barcode) and not found_fit:
        found_fit = find_fit(barcode[0:divider], barcode[divider:])
        if not found_fit:
            divider += 1
    return len(found_fit) if found_fit else len(barcode), found_fit if found_fit else barcode

def verify_barcode(instructions: str, barcode: str):
    for i in range(len(barcode)):
        instruction_index = i % len(instructions)
        if instructions[instruction_index] not in BLANK and barcode[i] not in BLANK and instructions[instruction_index] != barcode[i]:
            return False
    return True

def solution(lines):
    min_instructions = []
    for barcode in lines:
        min_instructions_for_barcode, instructions = get_smallest_instructions(barcode)
        print(f"Min instructions for {barcode} is: {min_instructions_for_barcode} | {instructions}")
        assert instructions and verify_barcode(instructions, barcode)
        min_instructions.append(min_instructions_for_barcode)
    print(f"Answer to part 1 is: {sum(min_instructions)}")

    giant_barcode = ""
    for barcode in lines:
        giant_barcode += barcode

    min_instructions_for_barcode, instructions = get_smallest_instructions(giant_barcode)
    print(f"Answer to part 2 is: {min_instructions_for_barcode}")


        
