with open("Dag_3/data.txt") as f:
    map = f.read().rstrip()

grid = []
for i in map:
    y = 0
    print(i)
    grid.append([y][i])
    if i == "\n":
        y += 1
print(grid)
