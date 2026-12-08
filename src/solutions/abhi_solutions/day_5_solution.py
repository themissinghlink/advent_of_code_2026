from itertools import product

START = 0


class MicrowaveOperation:
    def perform_operation(self, previous_value: int) -> int:
        raise NotImplementedError

    @classmethod
    def from_button(cls, button: str):
        return cls()

    def __str__(self):
        return ""


class AddDigitOperation(MicrowaveOperation):
    def __init__(self, value: int):
        self.A = value

    def perform_operation(self, previous_value: int) -> int:
        if self.A == 0:
            return self.A
        return int(f"{previous_value}{self.A}")

    @classmethod
    def from_button(cls, button):
        return cls(int(button))

    def __str__(self):
        return f"[{self.A}]"



class MultiplyOperation(MicrowaveOperation):
    def __init__(self, value: int):
        self.A = value

    def perform_operation(self, previous_value: int) -> int:
        return previous_value * self.A

    @classmethod
    def from_button(cls, button):
        button = button.replace("*", "")
        assert button.isnumeric()
        return cls(int(button))

    def __str__(self):
        return f"[*{self.A}]"


class DivideOperation(MicrowaveOperation):
    def __init__(self, value: int):
        self.A = value

    def perform_operation(self, previous_value: int) -> int:
        return int(previous_value / self.A)

    @classmethod
    def from_button(cls, button):
        button = button.replace("/", "")
        assert button.isnumeric()
        return cls(int(button))

    def __str__(self):
        return f"[/{self.A}]"


class ReplaceOperation(MicrowaveOperation):
    def __init__(self, a: int, b: int):
        self.A = a
        self.B = b

    def perform_operation(self, previous_value: int) -> int:
        val = str(previous_value)
        return int(val.replace(str(self.A), str(self.B)))

    @classmethod
    def from_button(cls, button: str):
        values = button.split("->")
        assert len(values) == 2
        assert all(v.isnumeric() for v in values)
        return cls(int(values[0]), int(values[1]))

    def __str__(self):
        return f"[{self.A}->{self.B}]"


class OctalOperation(MicrowaveOperation):
    def perform_operation(self, previous_value: int) -> int:
        return int(f"{previous_value:o}")

    def __str__(self):
        return f"[oct]"


class BackspaceOperation(MicrowaveOperation):
    def perform_operation(self, previous_value: int) -> int:
        v = str(previous_value)
        if previous_value == 0 or len(v) == 1:
            return 0
        return int(v[:-1])

    def __str__(self) -> str:
        return f"[bksp]"


def convert_to_operation(button: str) -> MicrowaveOperation:
    special_operations = {
        "*": MultiplyOperation,
        "/": DivideOperation,
        ">": ReplaceOperation,
        "oct": OctalOperation,
        "bksp": BackspaceOperation
    }
    # Strip brackets out.
    button = button.replace("]", "").replace("[", "")

    if button.isnumeric():
        return AddDigitOperation(button)
    else:
        for check, operation  in special_operations.items():
            if check in button:
                return operation.from_button(button)
    raise TypeError("invalid button")


def evaluate_sequence(start: int, sequence: list[MicrowaveOperation]) -> int:
    number = start
    for operation in sequence:
        number = operation.perform_operation(number)
    return number


def get_full_potential_solution_space(possible_operations: list[MicrowaveOperation]):
    explored = set([START])
    queue = [START]
    while queue:
        previous_value = queue.pop()
        for operation in possible_operations:
            new_value = operation.perform_operation(previous_value)
            if new_value not in explored and len(str(new_value)) < 5:
                queue.append(new_value)
                explored.add(new_value)
    return sum(list(explored))
        

def solution(lines):
    for line in lines:
        print(line)
        buttons = line.split(" ")
        operations = [
            convert_to_operation(button) for button in buttons
        ]
        sequences = list(product(operations, repeat=3)) + list(product(operations, repeat=2)) + [(o,) for o in operations]
        evals = [
            (sequence, evaluate_sequence(START, sequence)) for sequence in sequences
        ]
        space = {}
        for eval in evals:
            if eval[1] not in space:
                space[eval[1]] = [eval[0]]
            else:
                space[eval[1]].append(eval[0])
        print(f"Num keys is {len(space.keys())}")
        print(f"Sum of possible 1/2/3 choose numbers is: {sum(space.keys())}")
        print(get_full_potential_solution_space(operations))
