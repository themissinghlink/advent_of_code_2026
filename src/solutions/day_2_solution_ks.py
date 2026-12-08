def calc_step_count(start, end):
    diff = end - start
    if diff > 0:
        step_count = diff
    elif diff < 0:
        step_count = diff + 6
    elif diff == 0:
        step_count = 6
    return step_count

def rearrange_colors(lines):
    waypoint_count_dict = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    new_instructions  = ''
    for color in lines:
        waypoint_count_dict[color] = waypoint_count_dict[color] + 1

    for color in order: 
        if waypoint_count_dict[color] > 0:
            new_instructions = new_instructions + (color * waypoint_count_dict[color])

    return new_instructions

def calc_total_dist(instructions, waypoint_dict):
    start_color = 'r'
    total_step_count = 0
    for color in instructions:
        end_color = color
        step_count = calc_step_count(waypoint_dict[start_color], waypoint_dict[end_color])
        total_step_count = total_step_count + step_count 
        start_color = end_color
    return total_step_count

def solution (lines):
    waypoint_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
   
    #Call function to rearrange the instructions
    for lines in lines: 
        new_instructions = rearrange_colors(lines)
        total_step_count = calc_total_dist(new_instructions, waypoint_dict)

    print(f"robot total distance is: {total_step_count}")

