x = ["apple"]
print(x)
x = [s.upper() for s in x]
print(x)
x = [s.lower() for s in x]
print(x)

"""
x = "pPrintPrintPrintP"

start = 0

for _ in range(len(x)):
    pos = x.find('P',start)
    if pos == -1:
        break
    print(pos)
    start = pos+1

"""