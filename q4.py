rows = int(input(" number of rows: "))
cols = int(input(" number of columns: "))

print("Enter the elements row by row:")
matrix = []
for i in range(rows):
    matrix.append(list(map(int, input().split())))

transpose = [[matrix[j][i] for j in range(rows)] for i in range(cols)]

print("Transpose matrix:")
for row in transpose:
    print(*row)