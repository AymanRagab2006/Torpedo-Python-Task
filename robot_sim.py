def robot_sim(instructions, start):
    directions = ['North', 'East', 'South', 'West']
    x, y = start
    dir_idx = 0  # Start facing North
    for i in instructions:
        if i == 'L':
            dir_idx = (dir_idx - 1) % 4
        elif i == 'R':  
            dir_idx = (dir_idx + 1) % 4 # Turn right
        elif i == 'A':
            if directions[dir_idx] == 'North':
                y += 1
            elif directions[dir_idx] == 'East':
                x += 1
            elif directions[dir_idx] == 'South':
                y -= 1
            elif directions[dir_idx] == 'West':
                x -= 1
    return x, y
    