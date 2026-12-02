import numpy as np
import galois
from sympy import isprime

def is_prime_power_odd(q):
    """
    Verifica si q es potencia de un primo impar.
    Retorna True si existe primo impar p y entero n>=1 tal que q = p^n.
    """
    if q < 2:
        return False
    import math
    max_exp = int(math.log2(q)) + 2
    for n in range(1, max_exp):
        p_approx = round(q ** (1 / n))
        if p_approx ** n == q and isprime(p_approx) and p_approx % 2 == 1:
            return True
    return False

def jacobsthal_matrix(q):
    """
    Construye la matriz J de Jacobsthal orden q usando el carácter cuadrático en GF(q).
    J_{ij} = χ(i-j) donde χ es el carácter cuadrático en GF(q):
    χ(0) = 0, χ(x) = 1 si x es cuadrado, -1 si no es cuadrado.
    """
    GF = galois.GF(q)
    elements = GF.Range(0, q)  # arreglo de todos los elementos del cuerpo

    J = np.zeros((q, q), dtype=int)

    for i, a in enumerate(elements):
        for j, b in enumerate(elements):
            diff = a - b
            if diff == 0:
                J[i, j] = 0
            else:
                # calcular carácter cuadrático: diff^{(q-1)/2}
                val = diff ** ((q - 1) // 2)
                if val == 1:
                    J[i, j] = 1
                else:
                    J[i, j] = -1
    return J

def paley_type_I(q):
    """
    Construcción Paley Tipo I (q ≡ 3 mod 4).
    Matriz Hadamard de orden q+1, antisimétrica.
    """
    u = np.ones((q,1), dtype=int)
    J = jacobsthal_matrix(q)
    # J antisimétrica: verificar
    assert np.all(J.T == -J), "J no es antisimétrica, q debe ser 3 mod 4"

    zero = np.array([[0]])
    top = np.hstack((zero, u.T))
    bottom = np.hstack((-u, J))
    C = np.vstack((top, bottom))

    I = np.eye(q+1, dtype=int)
    H = I + C
    return H

def paley_type_II(q):
    """
    Construcción Paley Tipo II (q ≡ 1 mod 4).
    Matriz Hadamard de orden 2(q+1), simétrica.
    """
    u = np.ones((q,1), dtype=int)
    J = jacobsthal_matrix(q)
    # J simétrica
    assert np.all(J.T == J), "J no es simétrica, q debe ser 1 mod 4"

    zero = np.array([[0]])
    top = np.hstack((zero, u.T))
    bottom = np.hstack((u, J))
    C = np.vstack((top, bottom))
    I = np.eye(q+1, dtype=int)

    top_block = np.hstack((I + C, -I + C))
    bottom_block = np.hstack((-I + C, -I - C))
    H = np.vstack((top_block, bottom_block))
    return H

def normalize_hadamard(H):
    """
    Normaliza la matriz de Hadamard: hacer que la primera fila y primera columna sean +1.
    """
    n = H.shape[0]
    H = H.copy()
    for j in range(n):
        if H[0, j] == -1:
            H[:, j] *= -1
    for i in range(n):
        if H[i, 0] == -1:
            H[i, :] *= -1
    return H

def design_blocks(H):
    """
    Dado H matriz Hadamard orden 4m, normalizada,
    extrae submatriz H' eliminando fila y columna 0,
    genera matriz binaria A con a_{ij} = (1 + h'_{ij})/2
    y devuelve bloques del diseño 2-(4m-1,2m-1,m-1).
    """
    n = H.shape[0]
    if n % 4 != 0:
        raise ValueError("El orden de H debe ser múltiplo de 4 para generar diseño Hadamard")
    m = n // 4
    H_prime = H[1:, 1:]
    A = (1 + H_prime) // 2
    v = 4*m - 1
    k = 2*m - 1
    lam = m - 1

    print(f"\nParámetros del 2-diseño de Hadamard simétrico:\nv = {v}, k = {k}, λ = {lam}")

    blocks = []
    for i in range(v):
        block = (np.where(A[i, :] == 1)[0] + 1).tolist()
        blocks.append(block)

    return blocks, A

def main():
    q = int(input("Ingrese q>3 (potencia de primo IMPAR) para construir matriz de Paley: "))

    if not is_prime_power_odd(q):
        print("Error: q debe ser potencia de un primo impar")
        return

    if q % 4 == 3:
        print(f"q = {q} ≡ 3 mod 4, construyendo Paley Tipo I")
        H = paley_type_I(q)
    elif q % 4 == 1:
        print(f"q = {q} ≡ 1 mod 4, construyendo Paley Tipo II")
        H = paley_type_II(q)
    else:
        print("q debe ser congruente con 1 o 3 mod 4 para la construcción Paley")
        return

    H = H.astype(int)
    print("\nMatriz de Hadamard generada (sin normalizar):\n", H)
    H = normalize_hadamard(H)
    print("\nMatriz de Hadamard normalizada:\n", H)

    n = H.shape[0]
    if n % 4 != 0:
        print(f"Orden de matriz Hadamard = {n} no es múltiplo de 4, no se puede construir diseño Hadamard clásico.")
        return
    else:
        blocks, A = design_blocks(H)
        print("\nMatriz de incidencia del diseño:\n", A)
        print("\nBloques del diseño:")
        for i, b in enumerate(blocks):
            print(f"Bloque {i+1}: {b}")

if __name__ == "__main__":
    main()



