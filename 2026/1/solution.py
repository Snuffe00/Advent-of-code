
with open("numbers.txt") as f:
    tal = [int(rad) for rad in f.read().splitlines()]

digits = []
cameos = []

for i in tal:
    if i in digits:
        cameos[digits.index(i)] += 1
    elif i not in digits:
        digits.append(i)
        cameos.append(1)

första = andra = tredje = None

for i, x in enumerate(cameos):
    if första is None or x > cameos[första]:
        tredje = andra
        andra = första
        första = i
    elif andra is None or x > cameos[andra]:
        tredje = andra 
        andra = i
    elif tredje is None or x > cameos[tredje]:
        tredje = i

result = digits[första] * digits[andra] * digits[tredje]

print(result)

sämst = sämstare = sämsta = None

for i, y in enumerate(cameos):
    if sämst is None or y < cameos[sämst]:
        sämsta = sämstare
        sämstare = sämst
        sämst = i
    elif sämstare is None or y < cameos[sämstare]:
        sämsta = sämstare
        sämstare = i
    elif sämsta is None or y < cameos[sämsta]:
        sämsta

resu = digits[sämst] * digits[sämstare] * digits[sämsta]
print(resu)