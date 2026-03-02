import numpy as np

# 1. Setare seed pentru reproductibilitate
np.random.seed(42)  # Poți schimba 42 cu orice număr

print("=" * 60)
print("LABORATOR 2 - OPERAȚII CU MATRICE")
print("=" * 60)

# 1. Generare matrice aleatoare
print("\n1. GENERARE MATRICE ALEATOARE:")
A = np.random.randint(1, 11, size=(4, 3))
B = np.random.randint(1, 11, size=(3, 5))

print("Matricea A (4×3):")
print(A)
print("\nMatricea B (3×5):")
print(B)

# 2. Produs matriceal
print("\n2. PRODUS MATRICEAL C = A @ B:")
C = A @ B
print("Matricea C (4×5):")
print(C)

# 3. Calcule statistice
print("\n3. STATISTICI PENTRU MATRICEA C:")
print(f"Suma tuturor elementelor din C: {np.sum(C)}")
print(f"Media pe fiecare coloană (axis=0): {np.mean(C, axis=0)}")
print(f"Valoarea maximă globală din C: {np.max(C)}")

# 4. BONUS: Matrice pătratică, inversă și determinant
print("\n" + "=" * 60)
print("4. BONUS - MATRICE PĂTRATICĂ")
print("=" * 60)

# Generare matrice pătratică 3×3
np.random.seed(123)  # Seed diferit pentru bonus
M = np.random.randint(1, 11, size=(3, 3))
print("\nMatricea M (3×3):")
print(M)

# Calcul determinant
det_M = np.linalg.det(M)
print(f"\nDeterminantul matricei M: {det_M:.4f}")

# Verificare dacă matricea este inversabilă
if np.abs(det_M) < 1e-10:
    print("Matricea M este singulară (determinant ≈ 0) și nu poate fi inversată!")
else:
    # Calcul inversă
    M_inv = np.linalg.inv(M)
    print("\nInversa matricei M:")
    print(M_inv)
    
    # Verificare: M @ M_inv ≈ I (matricea identitate)
    I_calculat = M @ M_inv
    I_teoretic = np.eye(3)
    
    print("\nVerificare M @ M_inv (ar trebui să fie ≈ matricea identitate):")
    print(I_calculat)
    
    # Verificare cu np.allclose
    este_identitate = np.allclose(I_calculat, I_teoretic)
    print(f"\nM @ M_inv este aproximativ matricea identitate? {este_identitate}")
    
    if este_identitate:
        print("✓ Verificare trecută! M @ M_inv ≈ I")
    else:
        print("✗ Verificare eșuată - posibil erori de rotunjire")

print("\n" + "=" * 60)
print("SCRIPT FINALIZAT CU SUCCES!")
print("=" * 60)