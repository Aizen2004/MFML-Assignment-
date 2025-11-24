def gaussian_elimination(A):
    rows = len(A)
    cols = len(A[0])

    for i in range(rows):
        if A[i][i] == 0:
            for k in range(i+1, rows):
                if A[k][i] != 0:
                    A[i], A[k] = A[k], A[i]
                    break

        pivot = A[i][i]
        if pivot != 0:
            for j in range(i, cols):
                A[i][j] = A[i][j] / pivot

        for k in range(i+1, rows):
            factor = A[k][i]
            for j in range(i, cols):
                A[k][j] = A[k][j] - factor * A[i][j]

    return A


n = int(input("Enter number of rows: "))
m = int(input("Enter number of cols (including augmented column): "))

matrix = []
print("Enter the augmented matrix:")
for i in range(n):
    row = list(map(float, input().split()))
    matrix.append(row)


ref = gaussian_elimination(matrix)
print("\nRow Echelon Form (REF):")
for row in ref:
    print(row)
