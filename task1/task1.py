import sys

n = int(sys.argv[1])
m = int(sys.argv[2])
start = 1
path = ""

while True:
    path += str(start) #записываем в path первый

    start = ((start + m - 2) % n) + 1

    if start == 1:
        break

print(path)