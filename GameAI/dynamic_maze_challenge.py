import random

def initial_state(start_obstacle_col=5, start_direction=-1):
    global agent_row, agent_col, obstacle_row, obstacle_col,direction_col
    agent_row = 3
    agent_col = 4
    obstacle_row = 4  # 行
    obstacle_col = start_obstacle_col  # 列
    direction_col = start_direction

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
    elif action == actions[4]:
        pass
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

def evaluate(start_obstacle_col=5, start_direction=-1, episodes_test=20):
    global obstacle_col, direction_col
    global old_agent_row, old_agent_col
    global old_obstacle_row, old_obstacle_col
    wins_test = 0
    collisions_test = 0
    timeouts_test = 0
    steps_test = 0

    for episode in range(episodes_test):
        initial_state(start_obstacle_col, start_direction)  # 每一局开始前重置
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
            max_q = max(
                q_table.get((old_state, action), 0) for action in actions
            )
            best_actions = [
                a for a in actions
                if q_table.get((old_state, a), 0) == max_q
            ]
            action = random.choice(best_actions)
            if episode == 0 and step == 0:
                print("First action:", action)
            wallcollision = move_agent(action)
            win = detect_win(agent_row, agent_col)
            collision = detect_collision()
            # for row in range(len(maze)):
            #     for col in range(len(maze[row])):
            #         if row == agent_row and col == agent_col:
            #             print('A', end='')
            #         elif row == obstacle_row and col == obstacle_col:
            #             print('X', end='')
            #         else:
            #             print(maze[row][col], end="")
            #     print()
            # print("step:", step)
            # print("old_state:", old_state)
            # print("action:", action)
            if collision:
                collisions_test += 1
                break
            if win:
                steps_test += step + 1
                wins_test += 1
                break
        if win == False and collision == False:
            timeouts_test += 1


    win_test_rate = wins_test / episodes_test
    collision_test_rate = collisions_test / episodes_test
    timeout_test_rate = timeouts_test / episodes_test
    print("_Test_", "start_obstacle_col:", start_obstacle_col, "start_direction:", start_direction, "episodes_test:", episodes_test)
    if wins_test:
        average_steps = steps_test / wins_test
    else:
        average_steps = None
        print("0 Win Error")
    print("win_test_rate:", win_test_rate)
    print("collision_test_rate:", collision_test_rate)
    print("timeout_test_rate:", timeout_test_rate)
    print("Average steps:", average_steps)


maze = [
    "#########",
    "#########",
    "#########",
    "#### ####",
    "#       #",
    "#### ####",
    "####G####",
    "#########"
]
#初始值
actions = ["up", "down", "left", "right", "wait"]
q_table = {}
episodes = 3000
steps = 100
alpha = 0.1
gamma = 0.9
epsilon = 0.9
initial_conditions = [
    (2, -1), (3, -1), (3, 1),
    (5, -1), (5, 1), (6, 1)
]
#记录值
wins = 0
collisions = 0
timeouts = 0




for episode in range(episodes):          # 跑 100 局
    condition = random.choice(initial_conditions)
    initial_state(condition[0],condition[1])                 # 每一局开始前重置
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
print("______________Finished Learining______________")
print("win_rate:", win_rate)
print("collision_rate:", collision_rate)
print("timeout_rate:", timeout_rate)
print("Q-table size:", len(q_table))



evaluate(2, -1, 20)
evaluate(3, -1, 20)
evaluate(3, 1, 20)
evaluate(5, -1, 20)
evaluate(5, 1, 20)
evaluate(6, 1, 20)