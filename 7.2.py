import random
from public_functions import tracking_report
import time
random.seed(3)
maze = [
    list("#############"),
    list("# #         #"),
    list("# ### ### # #"),
    list("#   #   #   #"),
    list("### ### ### #"),
    list("# #   #   # #"),
    list("# ##  #   # #"),
    list("# #   # # # #"),
    list("# # ##### # #"),
    list("# #     # # #"),
    list("#   # # # # #"),
    list("#     #   #E#"),
    list("#############")
]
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
def learn(state, action, reward, new_state,valid_actions):
    if maze[new_state[0]][new_state[1]] == "E":
        best_future_score = 0
    else:
        # 计算下一位置所有有效动作中最高的 Q 值
        best_future_score = max(q_table[new_state][action] for action in valid_actions)

    current_score = q_table[state][action]
    better_score = reward + future_importance * best_future_score
    q_table[state][action] = round(current_score + learning_rate * (better_score - current_score),4)
def choose_action(state,valid_actions):
    if random.random() < epsilon:
        return random.choice(valid_actions)

    best_score = max(q_table[state][action] for action in valid_actions)
    best_actions = [action for action in valid_actions if q_table[state][action] == best_score]
    return random.choice(best_actions)
def show_maze():
    for row in range(len(maze)):
        for col in range(len(maze[row])):

            if row == agent_row and col == agent_col:
                print("A", end="")  # 显示AI
            else:
                print(maze[row][col], end="")
        print()
def get_valid_actions(state):
    actions = []
    row = state[0]
    col = state[1]
    if maze[row + 1][col] != "#":
        actions.append("DOWN")
    if maze[row - 1][col] != "#":
        actions.append("UP")
    if maze[row][col + 1] != "#":
        actions.append("RIGHT")
    if maze[row][col - 1] != "#":
        actions.append("LEFT")
    return actions

actions = ["UP", "DOWN", "LEFT", "RIGHT"]
future_importance = 0.9
learning_rate = 0.1
epsilon = 0.2       # 自由探索的概率
min_epsilon = 0.05
epsilon_decay = 0.98        # 概率衰减
q_table = {}
step_history = []

for episode in range(1000):      # episode章节
    agent_row = 1
    agent_col = 1
    # show_maze()
    for step in range(200):
        old_state = get_state()                             # 获取迈步前的坐标
        make_new_state_in_q_table(old_state)                # 生成新坐标q表
        action = choose_action(old_state,get_valid_actions(old_state))                   # 根据当前epsilon决定探索还是利用经验
        reward = move_agent(action)                         # 获得返回结果
        new_state = get_state()
        make_new_state_in_q_table(new_state)
        learn(old_state, action, reward, new_state,get_valid_actions(new_state))         # 根据这次经验更新Q值
        # show_maze()
        if maze[agent_row][agent_col] == "E":
            step_history.append(step+1)
            break
    else:
        step_history.append(None)
    epsilon = max(min_epsilon, epsilon * epsilon_decay)

#test
epsilon = 0
test_history = []
for episode in range(20):
    agent_row = 1
    agent_col = 1

    # show_maze()
    for step in range(200):
        old_state = get_state()  # 获取迈步前的坐标
        action = choose_action(old_state,get_valid_actions(old_state))  # 根据当前epsilon决定探索还是利用经验
        move_agent(action)
        # show_maze()
        if maze[agent_row][agent_col] == "E":
            test_history.append(step+1)
            break
    else:
        test_history.append(None)
# tracking_report(step_history,position="all")
# tracking_report(step_history,20,show_details=True)
# tracking_report(step_history,20,"last",True)
# tracking_report(test_history,position="all")
print("===== 前100轮 =====")
tracking_report(step_history, 100)

print("===== 前200轮 =====")
tracking_report(step_history, 200)

print("===== 前500轮 =====")
tracking_report(step_history, 500)

print("===== 全部1000轮 =====")
tracking_report(step_history, position="all")

show_maze()
print(q_table[(1, 1)])
print("终点前的Q值:", q_table[(10, 11)]["DOWN"])

# 第101～200轮
tracking_report(step_history[100:200], position="all")

# 第201～500轮
tracking_report(step_history[200:500], position="all")