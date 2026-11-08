maze = [
    "#########",
    "#A      #",
    "#       #",
    "#       #",
    "#       #",
    "#       #",
    "#      G#",
    "#########"
]
obstacle_row = 4            #行
obstacle_col = 4            #列
direction_col = 1
for step in range(10):
    next_col = obstacle_col + direction_col
    if next_col < 2:
        direction_col = 1
    if next_col > 6:
        direction_col = -1
    obstacle_col += direction_col
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if row==obstacle_row and col==obstacle_col:
                print("X",end="")
            else:
                print(maze[row][col],end="")
        print()