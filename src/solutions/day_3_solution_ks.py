
def check_if_square(point_x0, point_y0, num_rows, num_cols, lines):
    num_square = 0
    for cc in range(point_y0 + 1, num_cols):
        if lines[point_x0][cc] == '#':
            span = cc - point_y0
            if point_x0 + span < num_cols and point_y0 + span < num_rows and lines[point_x0][point_y0 + span] =='#' and lines[point_x0 + span][point_y0] == '#' and lines[point_x0 + span][point_y0 + span] == '#':
                num_square = num_square + 1

    return num_square

def check_if_tilted_square(point_x0, point_y0, num_rows, num_cols, lines):
    num_tilted_square = 0
    for x_span in range(1, num_rows):
        for y_span in range(1, num_cols):
            point_x1, point_y1 = point_x0 + x_span, point_y0 + y_span
            point_x2, point_y2 = point_x0 + y_span, point_y0 - x_span
            point_x3, point_y3 = point_x1 + y_span, point_y1 - x_span

            points = ((point_x1, point_y1), (point_x2, point_y2), (point_x3, point_y3))

            if all(0 <= x < num_rows and 0 <= y < num_cols for x, y in points) and all(lines[x][y] == '#' for x, y in points):
                num_tilted_square += 1
                    
    return num_tilted_square


def solution(lines):

    num_rows = len(lines)
    num_cols = len(lines[0])
    total_squares = 0
    total_tilted_squares = 0
    
    for r in range(num_rows):
        for c in range(num_cols):

            if lines[r][c] == '#':
                point_x0, point_y0 = r, c
                num_squares = check_if_square(point_x0, point_y0, num_rows, num_cols, lines)
                num_tilted_squares = check_if_tilted_square(point_x0, point_y0, num_rows, num_cols, lines)
                total_squares = total_squares + num_squares
                total_tilted_squares = total_tilted_squares + num_tilted_squares


    print(f"The total number of squares: {total_squares}")
    print(f"The total number of tilted squares: {total_tilted_squares}")
    print(f"Number of all squares is {total_squares + total_tilted_squares}")



                
    