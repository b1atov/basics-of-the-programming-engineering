x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())


def check_zona(x, y):
    if x > 0 and y > 0:
        return "I"
    elif x < 0 and y > 0:
        return "II"
    elif x < 0 and y < 0:
        return "III"
    else:
        return "IV"

z1, z2 = check_zona(x1,y1), check_zona(x2,y2)

print("Yes,", z1) if z1 == z2 else print("No")
