from importlib.util import module_from_spec, spec_from_file_location


class Solution:
    """
    A solution is a function that takes an input file
    reads it line by line into a list and provides it
    to a function that returns an output.
    """
    def __init__(self, input_filepath: str, solution_fn):
        self.input_filepath = input_filepath
        with open(input_filepath, "r") as fp:
            input_data = fp.read().splitlines()
        self.input_data = input_data
        self.solution_fn = solution_fn

    def apply(self):
        return self.solution_fn(self.input_data)


def load_fn_from_solution_path(path: str):
    spec = spec_from_file_location("solutions", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    solution_fn = module.solution
    if solution_fn:
        return solution_fn
    raise ValueError(f"No solution found in path: {path}")
