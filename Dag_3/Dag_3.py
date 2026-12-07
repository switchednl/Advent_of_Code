with open("Dag_3/data.txt") as f:
    grid = [list(line.rstrip()) for line in f]

one = -1
two = -1
x = 0
y = 0
z = 0
for j in range(len(grid)):
    for i in grid[x]:
        if i == "#":
            one = y
        y +=1
        for h in grid[x]:
            if h == "#" and z != y:
                two = h


        print(i)
    x += 1

#print(grid)
