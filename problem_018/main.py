

X = int(input())
k = int(input())

if k>=X:
    print(0)
else:
    i = X - 1

    while i % k != 0:
        i = i - 1

    print(i)