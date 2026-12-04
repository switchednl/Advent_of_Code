with open("Dag_2/data.txt") as f:
    steps = f

route = "roygbv"
distance = 0
step = "r"

for i in step:
    if i == step:
        distance += 6
    else:
        for r in route:
            if r != i:
                distance += 1

print(distance)

