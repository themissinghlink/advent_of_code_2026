# CLI For Advent of Code

When working on advent of code problems all you need to do is download the input and then
execute a solution against that input. This codebase provides a place to plop your solutions
and also has some utility functions for downloading your inputs to make development as fast as
possible.

## Setup

You need to get your session cookie from the advent of code website. First login and then right click and click inspect
to get developer tools. Go to the application tab, see cookies/advent of code site and you will see session variable. Copy that and run:

export AOC_SESSION={PASTE HERE}

Now you can download stuff from the site programatically.

## Downloading Inputs

uv run aoc load-inputs <URL_OF_INPUT> <FILE_NAME_OF_INPUT_YOUD_LIKE>

Check src/cli/inputs and you should see the file there!

## Applying solutions

Put your daily solutions in src/cli/solutions and make sure they contain a function called solution which takes a list of strings!
This CLI will actually apply that function against the input file you downloaded.

uv run aoc apply-solution <INPUT_FILE_NAME> <SOLUTION_FILE_NAME>

Example for 1:

```
abhi@Abhinavas-MacBook-Air advent_of_code_2026 % uv run aoc apply-solution day_1_input.txt day_1_solution.py
largest 3 is: [(6, 203), (7, 818), (6, 764)]
126865256
```