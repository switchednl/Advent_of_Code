with open("Dag_2/data.txt") as f:
    plan = f.read().strip()

def dag2_a(plan):
    route = ["r","o","y","g","b","v"]
    distance = 0
    for i in plan:
        if i == route[0]:
            distance += 6
        else:
            for r in range(5):
                if route[0] != i:
                    a = route.pop(0)
                    route.append(a)
                    distance += 1
                else:
                    break
    print(distance)

dag2_a(plan)

pattern = {"r":0, "v":1, "b":2, "g":3, "y":4, "o":5}
def dag2_b(plan, pattern):
    sorted_plan = sorted(plan, key=lambda x: pattern.get(x, 0))
    dag2_a(sorted_plan)

dag2_b(plan, pattern)