


smallest = None
second_smallest = None

x = int(input())

while x >= 0:
    if smallest is None or x < smallest:
     second_smallest = smallest
     smallest = x
    elif second_smallest is None or x < second_smallest:
       second_smallest = x
    x = int(input())

print(smallest,second_smallest)