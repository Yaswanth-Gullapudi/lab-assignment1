rA = int(input("Rows for A: "))
cA = int(input("Columns for A: "))
A = []
print("Enter Matrix A elements row by row:")
for i in range(rA):
    A.append(list(map(int, input().split())))

rB = int(input("Rows for B: "))
cB = int(input("Columns for B: "))
B = []
print("Enter Matrix B elements row by row:")
for i in range(rB):
    B.append(list(map(int, input().split())))

if cA != rB:
    print("Error: Matrices cannot be multiplied!")
else:
    result = []
    for i in range(rA):
        result.append([0] * cB)

    for i in range(rA):
        for j in range(cB):
            for k in range(cA):
                result[i][j] += A[i][k] * B[k][j]

    for row in result:

        print("result")
        print(*row)