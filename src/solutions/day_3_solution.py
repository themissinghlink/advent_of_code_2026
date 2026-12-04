def solution(lines):
    rows = len(lines)
    cols = len(lines[0]) if rows else 0
    max_span = min(rows, cols)

    part1 = 0
    part2 = 0

    for dr in range(max_span):
        for dc in range(1, max_span - dr):
            span = dr + dc
            for r1 in range(rows - span):
                for c1 in range(dr, cols - dc):
                    if (
                        lines[r1][c1] == "#"
                        and lines[r1 + dr][c1 + dc] == "#"
                        and lines[r1 + span][c1 + dc - dr] == "#"
                        and lines[r1 + dc][c1 - dr] == "#"
                    ):
                        if dr == 0:
                            part1 += 1
                        part2 += 1
    print(part1, part2)
    return part1, part2

# def solution(lines):
#     num_rows, num_columns = len(lines), len(lines[0])
#     # construct forest
#     forest = Forest(num_columns, num_rows)
#     for y, line in enumerate(lines):
#         for x, val in enumerate(list(line)):
#             if val == "#":
#                 forest.add_tree(x, y)
#     squares = forest.find_squares()
#     print(f"Number of squares is: {len(squares)}")

#     rotated_squares = forest.find_rotated_squares()
#     print(f"Number of rotated squares is: {len(rotated_squares)}")




        