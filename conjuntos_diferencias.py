from collections import Counter

def es_conjunto_diferencias(D, v, verbose=True):
    """
    Verifica si un conjunto D es un conjunto de diferencias (v, k, lam).

    Parámetros:
    - D: lista de enteros (el conjunto candidato)
    - v: entero, el módulo (Z_v)
    - verbose: si True, imprime detalles

    Retorna:
    - True si es un conjunto de diferencias, False si no
    - lam (valor calculado)
    - conteo de frecuencias
    - lista de diferencias
    """
    k = len(D)
    diferencias = [(x - y) % v for x in D for y in D if x != y]
    conteo = Counter(diferencias)

    total_difs = k * (k - 1)
    if (v - 1) == 0:
        return False, 0, conteo, diferencias
    if total_difs % (v - 1) != 0:
        if verbose:
            print("D no puede ser conjunto de diferencias porque k(k-1) no es divisible por (v-1).")
        return False, None, conteo, diferencias

    lam = total_difs // (v - 1)

    errores = []
    for i in range(1, v):
        if conteo[i] != lam:
            errores.append((i, conteo[i]))

    if verbose:
        print(f"\nMulticonjunto M de diferencias módulo {v}:")
        print(diferencias)
        print("\nFrecuencia de cada valor:")
        for i in range(v):
            print(f"{i}: {conteo[i]} veces")

    if not errores:
        if verbose:
            print(f"\nD es un ({v}, {k}, {lam})-conjunto de diferencias.")
        return True, lam, conteo, diferencias
    else:
        if verbose:
            print("\nD no es un conjunto de diferencias. Fallos en:")
            for i in errores:
                print(f"Valor {i[0]} aparece {i[1]} veces (valor esperado: lam={lam})")
        return False, lam, conteo, diferencias


# --------- BLOQUE PRINCIPAL ---------

# Entrada del usuario
entrada_D = input("Introduce el conjunto D (números separados por comas): ")
D = list(map(int, entrada_D.split(',')))
v = int(input("Introduce el valor de v (entero): "))

# Ejecutar función principal
es_conjunto_diferencias(D, v)
