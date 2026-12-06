with open("Dag_5/data.txt") as f:
    plan = f.read().strip()

replaced = plan.replace("[", "").replace("]", "")
seperated = replaced.split(" ")

def calc(i, value):
    saved = value
    if i.isnumeric() == True:
        if int(value) == 0:
            value = int(i)
        else:
            value *= 10
            value = value + int(i)
    elif i.startswith("*") == True:
        value *= int(i.replace("*", ""))
    elif i.startswith("/") == True:
        value = value // int(i.replace("/", ""))
    elif "->" in i:
        x = i.rsplit("->")
        a = x[0]
        b = x[1]
        c = str(value).replace(a, b)
        value = int(c)
    elif "oct" in i:
        x = oct(value)
        value = int(x.replace("0o", ""))
    elif "bksp" in i:
        if len(str(value)) == 1:
            value = 0
        else:
            value = value // 10
    if value >= 10000:
        value = saved
    return value

# getallen = set()
# value = 0

# for i in seperated:
#     x = calc(i, value)
#     if x != 0:
#         getallen.add(x)
#         for j in seperated:
#             y = calc(j, x)
#             getallen.add(y)
#             for h in seperated:
#                 z = calc(h, y)
#                 getallen.add(z)

# dag_5_b
getallen = set([0])
nieuwe_getallen = set([0])
while nieuwe_getallen != set():
    oude_getallen = nieuwe_getallen
    nieuwe_getallen = set()
    for getal in oude_getallen:
        for i in seperated:
            nieuwe_getallen.add(calc(i, getal))
    nieuwe_getallen = nieuwe_getallen.difference(getallen)
    getallen = getallen.union(nieuwe_getallen)
    print(len(getallen))


print(sum(getallen))

# einde = 0
# for i in getallen:
#     einde += i
# print(einde)
#print(f"{i} = {calc(i)}")