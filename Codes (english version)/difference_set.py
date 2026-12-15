from collections import Counter

def is_difference_set(D, v, verbose=True):
    """
    Checks whether a set D is a (v, k, lam) difference set.

    Parameters:
    - D: list of integers (the candidate set)
    - v: integer, the modulus (Z_v)
    - verbose: if True, prints details

    Returns:
    - True if it is a difference set, False otherwise
    - lam (calculated value)
    - frequency count
    - list of differences
    """
    k = len(D)
    differences = [(x - y) % v for x in D for y in D if x != y]
    count = Counter(differences)

    total_differences = k * (k - 1)
    if (v - 1) == 0:
        return False, 0, count, differences
    if total_differences % (v - 1) != 0:
        if verbose:
            print("D cannot be a difference set because k(k-1) is not divisible by (v-1).")
        return False, None, count, differences

    lam = total_differences // (v - 1)

    errors = []
    for i in range(1, v):
        if count[i] != lam:
            errors.append((i, count[i]))

    if verbose:
        print(f"\nMultiset M of differences modulo {v}:")
        print(differences)
        print("\nFrequency of each value:")
        for i in range(v):
            print(f"{i}: {count[i]} times")

    if not errors:
        if verbose:
            print(f"\nD is a ({v}, {k}, {lam})-difference set.")
        return True, lam, count, differences
    else:
        if verbose:
            print("\nD is not a difference set. Errors found at:")
            for i in errors:
                print(f"Value {i[0]} appears {i[1]} times (expected value: lam={lam})")
        return False, lam, count, differences


# --------- MAIN BLOCK ---------

# User input
input_D = input("Enter the set D (numbers separated by commas): ")
D = list(map(int, input_D.split(',')))
v = int(input("Enter the value of v (integer): "))

# Execute the main function
is_difference_set(D, v)
