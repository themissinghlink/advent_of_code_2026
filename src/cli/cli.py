import os

import click
import requests

from solutions.solutions import Solution, load_fn_from_solution_path

INPUT_DIRECTORY = "src/inputs"
SOLUTION_DIRECTORY = "src/solutions"

@click.group()
def cli() -> None:
    """Advent of Code 2026 helpers."""


@cli.command()
@click.argument("url")
@click.argument("target")
def load_inputs(url: str, target: str) -> None:
    session = os.environ.get("AOC_SESSION")
    if not session:
        raise click.UsageError("Set AOC_SESSION to your adventofcode.com session cookie.")

    response = requests.get(url, cookies={"session": session})
    response.raise_for_status()

    target_path = f"{INPUT_DIRECTORY}/{target}"
    with open(target_path, "wb+") as file:
        file.write(response.content)
    click.echo(f"Saved {target_path}")


@cli.command()
@click.argument("input_file")
@click.argument("solution_file")
def apply_solution(input_file: str, solution_file: str):
    target_path = f"{INPUT_DIRECTORY}/{input_file}"
    solution_fn = load_fn_from_solution_path(f"{SOLUTION_DIRECTORY}/{solution_file}")
    Solution(target_path, solution_fn).apply()
