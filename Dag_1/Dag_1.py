from itertools import islice

with open("Dag_1/data.txt") as f:
    getallen = [int(r) for r in f if r.strip()]

uniques = set(getallen)
score = {}


for i in uniques:
    s = getallen.count(i)
    score.update({i:s})

asc = {k: v for k, v in sorted(score.items(), key=lambda item: item[1], reverse=True)}
desc = {k: v for k, v in sorted(score.items(), key=lambda item: item[1])}
finaldict = dict(islice(asc.items(), 3))
finaldictdesc = dict(islice(desc.items(), 3))

resultasc = 1
resultdesc = 1

for k in finaldict:
    resultasc *= k
print(resultasc)

for k in finaldictdesc:
    resultdesc *= k
print(resultdesc)

