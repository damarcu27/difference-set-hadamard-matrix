# Difference sets and Hadamard matrices for the construction of combinatorial designs

![Type](https://img.shields.io/badge/type-software-blue)
![Technologies](https://img.shields.io/badge/Python-NumPy%20%7C%20Galois%20%7C%20SymPy-orange)
![Code](https://img.shields.io/badge/license-GPLv3-green)

🌐 🇪🇸 Spanish version: [README_es.md](README_es.md)

## Project Description

This repository contains Python implementations of different constructions and verification procedures related to the theory of difference sets and Hadamard matrices.

The main objective is to computationally study certain algebraic and combinatorial constructions, verifying their properties through explicit calculations and generating the associated balanced incomplete block designs (BIBDs) whenever the corresponding conditions are satisfied.

The codes are mainly based on the properties of the additive groups of finite fields, power residues, and quadratic characters.

---

## Repository Contents

The project is organized into four main sections.

### A. Verification of Difference Sets

A function is implemented to determine whether a subset `D` of `Z_v` constitutes a difference set with parameters `(v, k, lambda)`.

The procedure consists of:

1. Computing all ordered differences `(x - y) mod v`, for distinct elements `x` and `y` of the set D.
2. Constructing the multiset of differences.
3. Counting the frequency of occurrence of each nonzero element of `Z_v`.
4. Checking that every nonzero element appears exactly lambda times.

The necessary condition `k (k - 1) = lambda (v - 1)` is used.

The function returns:
- A Boolean value indicating whether the property is satisfied.
- The calculated value of lambda.
- The frequency counter.
- The list of computed differences.

### B. Constructions Using Powers in Finite Fields

Two implementations based on algebraic constructions of difference sets are included.

#### B.1. Quadratic Residues

A finite field of order `q` is considered, where `q = 4m - 1` and `m > 1`.

The set of nonzero quadratic residues is constructed, consisting of the squares of the nonzero elements of the finite field. The program then verifies whether this set is a difference set with parameters:

- `v = q`.
- `k = 2m - 1`.
- `lambda = m - 1`.

Once this property is confirmed, the blocks of the design are generated through the additive translates of the set by all elements of the finite field.

#### B.2. Biquadratic Residues

A construction based on the nonzero fourth powers of a finite field of order `q = 4m² + 1` is implemented, where `m` is an odd integer greater than 1.

The set consisting of the fourth powers of the nonzero elements of the finite field is constructed.

The program checks whether this set constitutes a difference set with parameters:

- `v = q`.
- `k = m²`.
- `lambda = (m² - 1) / 4`.

If the property is satisfied, the blocks of the design are constructed through the translates of the set by all elements of the field.

In both cases, the program first checks that the value of q is a prime power, which is a necessary condition for working with the corresponding finite field.

### C. Paley Constructions and Hadamard Matrices

This section contains an implementation of Hadamard matrix constructions using Paley's Type I and Type II methods.

First, the program checks that the parameter q is a power of an odd prime. Subsequently, the Jacobsthal matrix is constructed using the quadratic character of the finite field.

This character distinguishes between zero elements, nonzero quadratic residues, and non-quadratic residues.

Depending on the congruence of `q mod 4`, one of the following constructions is applied:

- **Paley Type I:** when q is congruent to 3 modulo 4. A Hadamard matrix of order `q + 1` is obtained.
- **Paley Type II:** when q is congruent to 1 modulo 4. A Hadamard matrix of order `2(q + 1)` is obtained.

Once the matrix has been constructed, it is normalized so that its first row and first column consist entirely of positive entries.

Finally, when the order of the matrix is divisible by 4, a balanced incomplete block design (BIBD) is obtained with parameters:

- `v = 4m - 1`.
- `k = 2m - 1`.
- `lambda = m - 1`.

To achieve this, the first row and first column of the normalized matrix are removed, and the resulting submatrix is transformed into a binary incidence matrix.

Each row of this matrix determines a block of the design.

---

## Requirements and Installation

The programs are developed in Python and use the following libraries:

- `numpy`: matrix operations and manipulation.
- `galois`: construction and operations in finite fields.
- `sympy`: primality testing and integer factorization.
- `collections`: use of `Counter` to count differences.

To install the dependencies, run:

    pip install numpy galois sympy

Python 3.10 or later is recommended.

---

## Running the Programs

Each section can be executed independently.

### A. Verification of Difference Sets

Run:

    python difference_set.py

The program requests:

- The candidate set `D`, entered as comma-separated numbers.
- The modulus `v`.

It then displays the computed differences, their frequencies, and the verification result.

### B.1. Quadratic Residues

Run:

    python quadratic_residues.py

An integer `r > 1` is requested, which determines the order of the field through `q = 4r - 1`.

The program checks whether `q` is a prime power, constructs the nonzero quadratic residues, and verifies the difference set property.

### B.2. Biquadratic Residues

Run:

    python biquadratic_residues.py

An odd integer `r > 1` is requested. The program calculates `q = 4r² + 1`, checks whether it is prime, and constructs the set of nonzero fourth powers.

It then verifies the difference set parameters and generates the corresponding blocks whenever the property is satisfied.

### C. Paley Constructions

Run:

    python paley_construction.py

An integer `q > 3` is requested, which must be a power of an odd prime. Depending on its congruence modulo 4, the corresponding Hadamard matrix is constructed. Subsequently, the matrix is normalized, and the incidence matrix of the associated design is obtained, together with its blocks.

---

## Repository Structure

```
Python Codes/
  ├── Codes (english version)/
  │   ├── difference_sets.py
  │   ├── quadratic_residues.py
  │   ├── biquadratic_residues.py
  │   └── paley_construction.py
  │
  ├── Codes (spanish version)/
  │   ├── conjuntos_diferencias.py
  │   ├── residuos_cuadraticos.py
  │   ├── residuos_bicuadraticos.py
  │   └── construccion_paley.py
  │
  ├── README.md
  ├── README_es.md
  ├── CITATION.cff
  └── LICENSE
```

---

## Mathematical Background

The implementations in this repository are based on the following concepts:

- Cyclic groups and additive groups of finite fields.
- Difference sets and multisets of differences.
- Quadratic residues and fourth powers.
- Balanced incomplete block designs (BIBDs).
- Quadratic characters and Jacobsthal matrices.
- Hadamard matrices.
- Paley Type I and Type II constructions.

The purpose of these implementations is to provide a computational tool for verifying the combinatorial properties of the constructions under study and visualizing the designs obtained from them.

---

## Remarks

- The programs perform computational verifications for the input parameters.
- Checking whether a number is a prime power is necessary before constructing the corresponding finite field.
- Explicitly generating all blocks and matrices may require considerable memory and computational time for large values of `q`.
- Computational verification allows specific examples to be checked, but it does not replace general mathematical proofs of the theorems.

---

## Citation

If you use these codes in academic or research work, please cite the corresponding Zenodo record. This repository includes a citation file (`CITATION.cff`) providing the necessary metadata.

---

## License

This software is distributed under the **GNU General Public License version 3.0 (GPLv3)**. It may be used, modified, and redistributed in accordance with the terms specified in the `LICENSE` file.

---

## Authorship

Project developed as part of a study on the construction of biplanes using difference sets and Hadamard matrices.

> **Daniel Martín-Cudero**
>
> Department of Financial Economics and Accounting,  
> Area of Mathematics Education,  
> Member of the Consolidated Research Group in STEM Education (GIESTEM),  
> Rey Juan Carlos University,  
> Madrid, Spain.
