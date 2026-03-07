

T = float(input())
U = str(input())



if U == "F" or U == "f":
    C = 5/9 * (T - 32)
    print(f"{C:.1f} C")

elif U == "C" or U == "c":
    F = 9/5 * T + 32
    print(f"{F:.1f} F")
 