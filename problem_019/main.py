N = int(input())

row = 0
while row < N:
    line = ""
    column = 0
    while column<N:
        line = line + "*"
        column = column + 1
    print(line)
    row = row + 1

