import random

def initial_state():
    global agent_row, agent_col, obstacle_row, obstacle_col,direction_col
    agent_row = 4
    agent_col = 4
    obstacle_row = 4  # 行
    obstacle_col = 5  # 列
    direction_col = -1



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
    global agent_row, agent_col, new_row, new_col
    new_row = agent_row
    new_col = agent_col
    if action == actions[0]:
        new_row -= 1
    elif action == actions[1]:
        new_row += 1
    elif action == actions[2]:
        new_col -= 1
    elif action == actions[3]:
        new_col += 1
    else:
        raise ValueError("Unknown action")
    if detect_wallcollision(new_row, new_col):
        return True
    agent_row = new_row
    agent_col = new_col
    return False

def get_state(agent_row, agent_col, obstacle_row, obstacle_col, direction_col):
    state = (
        agent_row,
        agent_col,
        obstacle_row,
        obstacle_col,
        direction_col
    )
    return state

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
#初始值
actions = ["up", "down", "left", "right"]
q_table = {}
episodes = 3000
steps = 100
alpha = 0.1
gamma = 0.9
epsilon = 0.9
#记录值
wins = 0
collisions = 0
timeouts = 0


for episode in range(episodes):          # 跑 100 局
    initial_state()                 # 每一局开始前重置
    for step in range(steps):
        old_state = get_state(
            agent_row, agent_col,
            obstacle_row, obstacle_col,
            direction_col
        )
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
        rate = random.random()
        if rate < epsilon:
            action = random.choice(actions)
        else:
            max_q = max(
                q_table.get((old_state, action), 0) for action in actions
            )

            best_actions = [
                a for a in actions
                if q_table.get((old_state, a), 0) == max_q
            ]

            action = random.choice(best_actions)

        wallcollision = move_agent(action)





        win = detect_win(agent_row, agent_col)

        # for row in range(len(maze)):
        #     for col in range(len(maze[row])):
        #         if row == agent_row and col == agent_col:
        #             print('A', end='')
        #         elif row == obstacle_row and col == obstacle_col:
        #             print('X', end='')
        #         else:
        #             print(maze[row][col], end="")
        #     print()
        collision = detect_collision()
        reward = get_reward(collision, wallcollision, win)
        new_state = get_state(
            agent_row, agent_col,
            obstacle_row, obstacle_col,
            direction_col
        )

        if (old_state, action) not in q_table:
            q_table[(old_state, action)] = 0

        max_next = max(
            q_table.get((new_state, action), 0) for action in actions
        )

        old_q = q_table[(old_state, action)]

        if collision or win:
            max_next = 0
        q_table[(old_state, action)] = old_q + alpha * (reward + gamma * max_next - old_q)
        if collision:
            collisions += 1
            break
        if win:
            wins += 1
            break
    if win == False and collision == False:
        timeouts += 1

    epsilon = max(epsilon*0.997, 0.05)


win_rate = wins/episodes
collision_rate = collisions/episodes
timeout_rate = timeouts/episodes

print("win_rate:", win_rate)
print("collision_rate:", collision_rate)
print("timeout_rate:", timeout_rate)


