import numpy as np
import galois
from sympy import isprime

def is_odd_prime_power(q):
    """
    Checks whether q is a power of an odd prime.
    Returns True if there exists an odd prime p and an integer n >= 1
    such that q = p^n.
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
    Constructs the Jacobsthal matrix J of order q using the
    quadratic character over GF(q).

    J_{ij} = χ(i-j), where χ is the quadratic character over GF(q):
    χ(0) = 0, χ(x) = 1 if x is a square, and -1 otherwise.
    """
    GF = galois.GF(q)
    elements = GF.Range(0, q)  # Array containing all elements of the field

    J = np.zeros((q, q), dtype=int)

    for i, a in enumerate(elements):
        for j, b in enumerate(elements):
            diff = a - b
            if diff == 0:
                J[i, j] = 0
            else:
                # Calculate the quadratic character: diff^{(q-1)/2}
                val = diff ** ((q - 1) // 2)
                if val == 1:
                    J[i, j] = 1
                else:
                    J[i, j] = -1
    return J

def paley_type_I(q):
    """
    Paley Type I construction (q ≡ 3 mod 4).
    Antisymmetric Hadamard matrix of order q+1.
    """
    u = np.ones((q, 1), dtype=int)
    J = jacobsthal_matrix(q)

    # J is antisymmetric: verify
    assert np.all(J.T == -J), "J is not antisymmetric; q must be congruent to 3 mod 4"

    zero = np.array([[0]])
    top = np.hstack((zero, u.T))
    bottom = np.hstack((-u, J))
    C = np.vstack((top, bottom))

    I = np.eye(q + 1, dtype=int)
    H = I + C
    return H

def paley_type_II(q):
    """
    Paley Type II construction (q ≡ 1 mod 4).
    Symmetric Hadamard matrix of order 2(q+1).
    """
    u = np.ones((q, 1), dtype=int)
    J = jacobsthal_matrix(q)

    # J is symmetric
    assert np.all(J.T == J), "J is not symmetric; q must be congruent to 1 mod 4"

    zero = np.array([[0]])
    top = np.hstack((zero, u.T))
    bottom = np.hstack((u, J))
    C = np.vstack((top, bottom))
    I = np.eye(q + 1, dtype=int)

    top_block = np.hstack((I + C, -I + C))
    bottom_block = np.hstack((-I + C, -I - C))
    H = np.vstack((top_block, bottom_block))
    return H

def normalize_hadamard(H):
    """
    Normalizes the Hadamard matrix so that its first row
    and first column consist entirely of +1 entries.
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
    Given a normalized Hadamard matrix H of order 4m,
    extracts the submatrix H' by deleting row and column 0,
    constructs the binary matrix A with a_{ij} = (1 + h'_{ij})/2,
    and returns the blocks of the symmetric Hadamard
    2-(4m-1, 2m-1, m-1) design.
    """
    n = H.shape[0]
    if n % 4 != 0:
        raise ValueError("The order of H must be a multiple of 4 to generate a Hadamard design")

    m = n // 4
    H_prime = H[1:, 1:]
    A = (1 + H_prime) // 2
    v = 4 * m - 1
    k = 2 * m - 1
    lam = m - 1

    print(f"\nParameters of the symmetric Hadamard 2-design:\nv = {v}, k = {k}, λ = {lam}")

    blocks = []
    for i in range(v):
        block = (np.where(A[i, :] == 1)[0] + 1).tolist()
        blocks.append(block)

    return blocks, A

def main():
    q = int(input("Enter q > 3 (odd prime power) to construct a Paley matrix: "))

    if not is_odd_prime_power(q):
        print("Error: q must be a power of an odd prime")
        return

    if q % 4 == 3:
        print(f"q = {q} ≡ 3 mod 4, constructing Paley Type I")
        H = paley_type_I(q)
    elif q % 4 == 1:
        print(f"q = {q} ≡ 1 mod 4, constructing Paley Type II")
        H = paley_type_II(q)
    else:
        print("q must be congruent to 1 or 3 mod 4 for the Paley construction")
        return

    H = H.astype(int)
    print("\nGenerated Hadamard matrix (unnormalized):\n", H)

    H = normalize_hadamard(H)
    print("\nNormalized Hadamard matrix:\n", H)

    n = H.shape[0]
    if n % 4 != 0:
        print(f"Hadamard matrix order = {n} is not a multiple of 4; a classical Hadamard design cannot be constructed.")
        return
    else:
        blocks, A = design_blocks(H)
        print("\nIncidence matrix of the design:\n", A)

        print("\nDesign blocks:")
        for i, b in enumerate(blocks):
            print(f"Block {i+1}: {b}")

if __name__ == "__main__":
    main()
