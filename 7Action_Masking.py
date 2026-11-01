import random
import time
random.seed(42)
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


#Tracking
suc = 0
fail = 0
for i in step_history:
    if i is not None:
        suc += 1
    else:
        fail += 1
step_history_len = len(step_history)
suc_rate = suc/step_history_len*100
print("Total Episodes:",step_history_len)
print("Success:",suc)
print("Failed:",fail)
print("Success Rate:",suc_rate)

suc_f20 = 0
fail_f20 = 0
ave_f20 = []

for i in step_history[:20]:
    if i is not None:
        suc_f20 += 1
        ave_f20.append(i)
    else:
        fail_f20 += 1
print("前 20 轮的数据",step_history[:20],"成功率:",suc_f20/20*100,sep="\n")
if ave_f20:
    print("平均前 20 轮的数据为",sum(ave_f20)/len(ave_f20))
else:
    print("前20轮没有成功记录，无法计算平均步数。")
suc_l20 = 0
fail_l20 = 0
ave_l20 = []

for i in step_history[-20:]:
    if i is not None:
        suc_l20 += 1
        ave_l20.append(i)
    else:
        fail_l20 += 1

print("后 20 轮的数据",step_history[-20:],"成功率:",suc_l20/20*100,sep="\n")
if ave_l20:
    print("平均后 20 轮的数据为",sum(ave_l20)/len(ave_l20))
else:
    print("后20轮没有成功记录，无法计算平均步数。")
suc_total = 0
fail_total = 0
ave_total = []
for i in step_history:
    if i is not None:
        suc_total += 1
        ave_total.append(i)
    else:
        fail_total += 1
if ave_total:
    print("在",len(step_history),"轮里的平均数据为",sum(ave_total)/len(ave_total))
else:
    print("在",len(step_history),"轮内没有成功记录，无法计算平均步数。")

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
suc_test = 0
fail_test = 0
ave_test = []
for i in test_history:
    if i is not None:
        suc_test += 1
        ave_test.append(i)
    else:
        fail_test += 1
print("Test Success Rate:", suc_test / len(test_history) * 100)
if ave_test:
    print("在",len(test_history),"轮测试里的平均数据为",sum(ave_test)/len(ave_test))
else:
    print("在",len(test_history),"轮测试内没有成功记录，无法计算平均步数。")

print(q_table[(1, 1)])
print("Test History:", test_history)
print("终点前的Q值:", q_table[(10, 11)]["DOWN"])