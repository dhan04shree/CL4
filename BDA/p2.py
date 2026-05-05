# #Implement Matrix Multiplication using Map-Reduce

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

m, n, p = len(A), len(A[0]), len(B[0])

# Map + Shuffle
data = {}
for i in range(m):
    for j in range(p):
        data[(i, j)] = []
        for k in range(n):
            data[(i, j)].append((A[i][k], B[k][j]))

# Reduce
C = [[0]*p for _ in range(m)]

for (i, j), values in data.items():
    total = 0
    for a, b in values:
        total += a * b
    C[i][j] = total

# Output
print("Result:")
for row in C:
    print(row)