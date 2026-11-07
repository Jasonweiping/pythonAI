import random
from MazeAI_functions import tracking_report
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
def train_dis_seed(seed,episodes=1000):
    global q_table, epsilon, agent_row, agent_col
    random.seed(seed)
    q_table = {}
    epsilon = 0.2
    step_history = []

    for episode in range(episodes):  # episode章节
        agent_row = 1
        agent_col = 1
        # show_maze()
        for step in range(200):
            old_state = get_state()  # 获取迈步前的坐标
            make_new_state_in_q_table(old_state)  # 生成新坐标q表
            action = choose_action(old_state, get_valid_actions(old_state))  # 根据当前epsilon决定探索还是利用经验
            reward = move_agent(action)  # 获得返回结果
            new_state = get_state()
            make_new_state_in_q_table(new_state)
            learn(old_state, action, reward, new_state, get_valid_actions(new_state))  # 根据这次经验更新Q值
            # show_maze()
            if maze[agent_row][agent_col] == "E":
                step_history.append(step + 1)
                break
        else:
            step_history.append(None)
        epsilon = max(min_epsilon, epsilon * epsilon_decay)

    return step_history
def evaluate_agent():
    global epsilon, agent_row, agent_col
    old_epsilon = epsilon
    # test
    epsilon = 0
    test_history = []
    for episode in range(20):
        agent_row = 1
        agent_col = 1
        # show_maze()
        for step in range(200):
            old_state = get_state()

            if old_state not in q_table:
                action = random.choice(get_valid_actions(old_state))
            else:
                action = choose_action(old_state, get_valid_actions(old_state))

            move_agent(action)
            # show_maze()
            if maze[agent_row][agent_col] == "E":
                test_history.append(step + 1)
                break
        else:
            test_history.append(None)
    epsilon = old_epsilon
    return test_history
def tracking(history):
    print("===== 前100轮 =====")
    tracking_report(history, 100)
    print("===== 第100~200轮 =====")
    tracking_report(history[100:200], position="all")
    print("===== 前200轮 =====")
    tracking_report(history, 200)
    print("===== 第200~500轮 =====")
    tracking_report(history[200:500], position="all")
    print("===== 前500轮 =====")
    tracking_report(history, 500)
    print("===== 全部1000轮 =====")
    tracking_report(history, position="all")


actions = ["UP", "DOWN", "LEFT", "RIGHT"]
future_importance = 0.9
learning_rate = 0.1
epsilon = 0.2       # 自由探索的概率
min_epsilon = 0.05
epsilon_decay = 0.98        # 概率衰减
q_table = {}
step_history = []

# ave_suc_rate = 0
# for seed in range(10):
#     history = train_dis_seed(seed)
#     success = sum(i is not None for i in history[:100])
#     rate = success / len(history[:100]) * 100
#     ave_suc_rate += rate
#     print(f"Seed {seed}: {rate:.2f}%")
# ave_suc_rate /= 10
# print("10次实验前一百平均成功率:", ave_suc_rate)

mrates = []
for episodes in [100, 1000]:
    rates = []
    for seed in range(10):

        history = train_dis_seed(seed, episodes)
        test_history = evaluate_agent()
        success = sum(i is not None for i in test_history)
        rate = success / len(test_history) * 100
        rates.append(rate)
    mrates.append(sum(rates)/len(rates))
for episodes, rate in zip([100, 1000], mrates):
    print(f"训练 {episodes} 轮后，平均测试成功率: {rate:.2f}%")