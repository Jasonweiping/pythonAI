

def detect_collision():
    same_position = (
        agent_row == obstacle_row
        and agent_col == obstacle_col
    )

    swapped_position = (
        (old_agent_row, old_agent_col) == (obstacle_row, obstacle_col)
        and
        (old_obstacle_row, old_obstacle_col) == (agent_row, agent_col)
    )

    return same_position or swapped_position
def detect_wallcollision(next_row, next_col):
    return maze[next_row][next_col] == "#"
def detect_win(next_row, next_col):
    return maze[next_row][next_col] == "G"

def get_reward(collision, wallcollision, win):
    ret = 0
    if collision:
        ret -= 10
    if wallcollision:
        ret -= 1
    if win:
        ret += 9.9
    return ret-0.05

def move_agent(action):
    if action == action[0]:
        wallcollision = detect_wallcollision(agent_row - 1, agent_col)
        if not wallcollision:
            agent_row -= 1
    if action == action[1]:
        wallcollision = detect_wallcollision(agent_row + 1, agent_col)
        if not wallcollision:
            agent_row -= 1
    if action == action[2]:
        wallcollision = detect_wallcollision(agent_row, agent_col - 1)
        if not wallcollision:
            agent_row -= 1
    if action == action[3]:
        wallcollision = detect_wallcollision(agent_row, agent_col - 1)
        if !(wallcollision):
            agent_row -= 1
    return wallcollision


maze = [
    "#########",
    "#       #",
    "#       #",
    "#       #",
    "#       #",
    "#       #",
    "#      G#",
    "#########"
]
actions = ["up", "down", "left", "right"]
agent_row = 4
agent_col = 4
obstacle_row = 4            #行
obstacle_col = 5            #列
direction_col = -1
for step in range(10):
    old_agent_row = agent_row
    old_agent_col = agent_col
    old_obstacle_row = obstacle_row
    old_obstacle_col = obstacle_col

    # 障碍物移动
    next_col = obstacle_col + direction_col
    if next_col < 2:
        direction_col = 1
    if next_col > 6:
        direction_col = -1
    obstacle_col += direction_col

    # agent移动
    if not wallcollision:
        agent_col += 1
    win = detect_win(agent_row, agent_col)

    wallcollision = move_agent

    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if row==agent_row and col==agent_col:
                print('A',end='')
            elif row==obstacle_row and col==obstacle_col:
                print('X',end='')
            else:
                print(maze[row][col],end="")
        print()
    collision = detect_collision()
    reward = get_reward(collision, wallcollision, win)
    print("Reward:", reward)
    if collision or win:
        break

