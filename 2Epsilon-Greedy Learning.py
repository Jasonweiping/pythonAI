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
def make_state_if_needed(state):
    if state not in q_table:
        q_table[state] = {
            "UP": 0,
            "DOWN": 0,
            "LEFT": 0,
            "RIGHT": 0
        }
def learn(state, action, reward):
    q_table[state][action] += reward
def choose_action(state):
    if random.random() < epsilon:
        return random.choice(actions)

    return max(q_table[state], key=q_table[state].get)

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
q_table = {}
while True:
    for row in range(len(maze)):
        for col in range(len(maze[row])):

            if row == agent_row and col == agent_col:
                print("A", end="")
            else:
                print(maze[row][col], end="")
        print()

    if maze[agent_row][agent_col] == "G":
        print("Goal reached!")
        break

    old_state = get_state()
    make_state_if_needed(old_state)
    action = choose_action(old_state)
    reward = move_agent(action)
    learn(old_state,action,reward)
    print("action:", action, "reward:", reward)
    # time.sleep(0.3)



print(q_table)

