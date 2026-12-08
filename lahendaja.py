import numpy as np

# Näidismaatriks A (suvalise suurusega n x n)
A = np.array([
    [2, 1, -1],
    [-3, -1, 2],
    [-2, 1, 2]
], dtype=float)

# Vabaliikmete vektor b (pikkusega n)
b = np.array([8, -11, -3], dtype=float)

# 1. Determinandi arvutamine
det = np.linalg.det(A)
print(f"Determinant: {det:.4f}")

# 2. Lineaarvõrrandisüsteemi Ax = b lahendamine
if not np.isclose(det, 0):  # Kontrollime, et determinant poleks 0
    x = np.linalg.solve(A, b)
    print("Lahendid (x):", x)
else:
    print("Lahendit pole, determinant on 0")