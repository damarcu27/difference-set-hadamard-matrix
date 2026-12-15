from galois import GF
from collections import Counter
from sympy import factorint, isprime

def es_conjunto_diferencias(D, v, verbose=True):
    k = len(D)
    diferencias = [(int(x - y) % v) for x in D for y in D if x != y]
    conteo = Counter(diferencias)

    total_difs = k * (k - 1)
    if (v - 1) == 0 or total_difs % (v - 1) != 0:
        if verbose:
            print("R no puede ser conjunto de diferencias: k(k-1) no divisible por v-1.")
        return False, None, conteo

    lam = total_difs // (v - 1)
    errores = [i for i in range(1, v) if conteo[i] != lam]

    if verbose:
        print(f"\nMulticonjunto de diferencias módulo {v}:")
        print(diferencias)
        print("\nFrecuencia de cada valor:")
        for i in range(1, v):
            print(f"{i}: {conteo[i]} veces")

    if not errores:
        if verbose:
            print(f"\nR es un ({v}, {k}, {lam})-conjunto de diferencias.")
        return True, lam, conteo
    else:
        if verbose:
            print("\nR no es conjunto de diferencias. Fallos en:")
            for i in errores:
                print(f"{i}: {conteo[i]} (valor esperado: lam={lam})")
        return False, lam, conteo

def generar_diseño_cuartas_potencias():
    r = int(input("Introduce un valor impar de r (r > 1): "))
    
    if r <= 1 or r % 2 == 0:
        print("r debe ser un entero impar mayor que 1.")
        return

    q = 4 * r**2 + 1
    print(f"Calculando para q = 4r^2 + 1 = {q}")
    
    # Verificar que q sea potencia de primo
    if not isprime(q):
        print("q no es primo: no aplicable.")
        return
    
    print("q es primo: válido.")

    # Crear el cuerpo finito F_q
    GFq = GF(q)
    Fq = [GFq(i) for i in range(q)]
    Fq_star = [x for x in Fq if x != 0]

    # Conjunto de cuartas potencias no nulas
    R = set([int(x**4) for x in Fq_star])

    print(f"\nConjunto R (cuartas potencias no nulas) en F_{q}:")
    print(sorted(R, key=int))

    # Verificar si es conjunto de diferencias
    es_dif, lam, _ = es_conjunto_diferencias(list(R), q)

    if es_dif:
        # Construir bloques del diseño
        bloques = [sorted([int(g + GFq(r)) for r in R]) for g in Fq]
        print("\nBloques del diseño que genera R:")
        for i, B in enumerate(bloques):
            print(f"Bloque {i}: {B}")

generar_diseño_cuartas_potencias()
