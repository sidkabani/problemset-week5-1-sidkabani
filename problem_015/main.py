


N = int(input())
k = int(input())

sum = 0
i = 1

while i <= N:
    if i %k == 0:
        sum = sum + i
    i = i + 1

print(sum)

