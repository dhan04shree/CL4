import sys

# Matrix dimensions (change if needed)
n = 2  # columns of A = rows of B

for line in sys.stdin:
    matrix, i, j, value = line.strip().split(",")
    i, j, value = int(i), int(j), int(value)

    if matrix == "A":
        for col in range(n):
            print(f"{i},{col}\tA,{j},{value}")
    else:  # matrix B
        for row in range(n):
            print(f"{row},{j}\tB,{i},{value}")