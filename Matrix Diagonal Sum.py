n = int(input("Matrix ka size dalein (jaise 3 for 3x3): "))
matrix = []

print(f"\nAb {n}x{n} matrix ke elements row-wise dalein:")
for i in range(n):
    row = []
    for j in range(n):
        val = int(input(f"Element [{i}][{j}] dalein: "))
        row.append(val)
    matrix.append(row)

print("\nAapki Matrix:")
for r in matrix:
    print(r)

primary_sum = 0
secondary_sum = 0

for i in range(n):
    primary_sum += matrix[i][i]
    secondary_sum += matrix[i][n - 1 - i]

print("\nPrimary Diagonal Sum:", primary_sum)
print("Secondary Diagonal Sum:", secondary_sum)
