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

    if maze[agent_row][agent_col] == "G":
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

    q_table[state][action] = current_score + learning_rate * (
        better_score - current_score
    )
def choose_action(state):
    if random.random() < epsilon:
        return random.choice(actions)
    best_score = max(q_table[state].values())
    best_actions = [action for action in actions if q_table[state][action] == best_score]
    return random.choice(best_actions)



maze = [
    ["#", "#", "#", "#", "#"],
    ["#", " ", " ", " ", "#"],
    ["#", " ", "#", " ", "#"],
    ["#", " ", " ", "G", "#"],
    ["#", "#", "#", "#", "#"]
]
actions = ["UP", "DOWN", "LEFT", "RIGHT"]
agent_row = 1
agent_col = 1
epsilon = 0.2
future_importance = 0.9
learning_rate = 0.1
q_table = {}
while True:
    for row in range(len(maze)):
        for col in range(len(maze[row])):

            if row == agent_row and col == agent_col:
                print("A", end="")                      #显示AI
            else:
                print(maze[row][col], end="")
        print()

    if maze[agent_row][agent_col] == "G":
        print("Goal reached!")                          #通关报道
        break






    old_state = get_state()                             #获取迈步前的坐标
    make_new_state_in_q_table(old_state)                #生成新坐标q表
    action = choose_action(old_state)                   #20%随街，80%根据经验
    reward = move_agent(action)                         #获得返回结果
    new_state = get_state()
    make_new_state_in_q_table(new_state)
    learn(old_state, action, reward, new_state)  # 根据这次经验更新Q值


    print("action:", action, "reward:", reward)
    time.sleep(1)
    print(q_table)





print(q_table)



# 多回合训练（Episodes）：走到终点以后重新回起点，但保留 q_table。
# 限制每局最大步数：防止某一局一直绕圈。
# 记录成绩：每一局用了多少步到终点，看 AI 是否真的越来越快。
# 训练完成后测试：关闭随机探索，让 AI 只靠学到的经验走一次。
# 最后才做 Random Maze：换随机迷宫测试它是不是只背地图。