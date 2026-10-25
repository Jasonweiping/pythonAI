import random
import time

def move_agent(direction):
    global agent_row, agent_col

    new_row = agent_row
    new_col = agent_col

    if direction == "UP":
        new_row -= 1
    elif direction == "DOWN":
        new_row += 1
    elif direction == "LEFT":
        new_col -= 1
    elif direction == "RIGHT":
        new_col += 1

    if maze[new_row][new_col] == "#":
        return -1

    agent_row = new_row
    agent_col = new_col

    if maze[agent_row][agent_col] == "E":
        return 10

    return -0.05
def get_state():
    return (agent_row, agent_col)
def make_new_state_in_q_table(state):
    if state not in q_table:
        q_table[state] = {
            "UP": 0,
            "DOWN": 0,
            "LEFT": 0,
            "RIGHT": 0
        }
def learn(state, action, reward, new_state):                            #好像可改良 =+

    current_score = q_table[state][action]

    best_future_score = max(q_table[new_state].values())

    better_score = reward + future_importance * best_future_score

    q_table[state][action] = round(current_score + learning_rate * (better_score - current_score),4)
def choose_action(state):
    if random.random() < epsilon:
        return random.choice(actions)

    best_score = max(q_table[state].values())
    best_actions = [action for action in actions if q_table[state][action] == best_score]
    return random.choice(best_actions)
def show_maze():
    for row in range(len(maze)):
        for col in range(len(maze[row])):

            if row == agent_row and col == agent_col:
                print("A", end="")  # 显示AI
            else:
                print(maze[row][col], end="")
        print()


maze = [
    ["#", "#", "#", "#", "#"],
    ["#", " ", " ", " ", "#"],
    ["#", " ", "#", " ", "#"],
    ["#", " ", " ", "E", "#"],
    ["#", "#", "#", "#", "#"]
]
actions = ["UP", "DOWN", "LEFT", "RIGHT"]
future_importance = 0.9
learning_rate = 0.1
epsilon = 0.2       # 自由探索的概率
min_epsilon = 0.05
epsilon_decay = 0.98        # 概率衰减
q_table = {}


for episode in range(100):      # episode章节
    agent_row = 1
    agent_col = 1


    show_maze()
    for step in range(200):
        old_state = get_state()                             # 获取迈步前的坐标
        make_new_state_in_q_table(old_state)                # 生成新坐标q表
        action = choose_action(old_state)                   # 根据当前epsilon决定探索还是利用经验
        reward = move_agent(action)                         # 获得返回结果
        new_state = get_state()
        make_new_state_in_q_table(new_state)
        learn(old_state, action, reward, new_state)  # 根据这次经验更新Q值
        show_maze()
        if maze[agent_row][agent_col] == "E":
            print("Episode:", episode + 1, "Steps:", step + 1)
            break
    else:
        print("Episode:", episode + 1, "Failed")
        print("action:", action, "reward:", reward)
        time.sleep(1)
        print(q_table)
    epsilon = max(min_epsilon, epsilon * epsilon_decay)

    print(q_table)


