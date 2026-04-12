# PYTHON PATTERNS


# 1. Right angled triangle
for i in range(1, 7):
    print("* "*i)
print("\n")


# 2.Inverted right angle trangle
for i in range(7, 0, -1):
    print("* " *i)


# 3.Pyramid pattern
for i in range(1, 7):
    print(" "*(6 - i)+ "* "*i)
print("\n")


# 4.Inverted pyramid patter
for i in range(7, 0, -1):
    print(" "*(7 -i)+ "* " * i)
print("\n")

# 5.Diamond pattern
# for top pyramid
for i in range(1, 7):
    print(" "*(6 - i)+ "* "*i)

# for bottom pyramid
for i in range(7, 0, -1):
    print(" "*(7 - i)+ "* "*i)
print("\n")

# 6.Square pattern
for i in range(1, 6):
    print("* " *5)
print("\n")
    # or
n = 5

for i in range(n):
    if i == 0 or i == n - 1:
        print("* " * n)
    else:
        print("* " + "  " * (n - 2) + "* ")
print("\n")



# 7.Right angled traignle by using numbers
for i in range(1, 7):
    for j in range(1, i + 1):
        print(j, end = " ")
    print()

    # or
rows = 6

for i in range(1, rows + 1):
    print((str(i) + " ") * i)
print("\n")

# 8.Inverted Right angled traignle by using numbers
for i in range(7, 0, -1):
    for j in range(1, i + 1):
        print(j, end = " ")
    print()
print("\n")

# 9.Floyd’s Triangle
num = 1
for i in range(7):
    for j in range(1, i + 1):
        print(num, end = " ")
        num += 1
    print()
print("\n")

# 10. hallo right angle triangle
for i in range(1, 7):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == 6:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()