import math

def cholesky_decomposition(A):
    n = len(A)
    L = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for j in range(i + 1):
            sum_val = sum(L[i][k] * L[j][k] for k in range(j))

            if i == j:
                L[i][j] = math.sqrt(A[i][i] - sum_val)
            else:
                L[i][j] = (A[i][j] - sum_val) / L[j][j]

    return L


n = int(input("Enter the order of matrix A: "))

A = []
print("Enter the matrix elements row by row:")
for i in range(n):
    row = list(map(float, input().split()))
    A.append(row)

L = cholesky_decomposition(A)

print("\nCholesky Lower Triangular Matrix L:")
for row in L:
    print(row)
