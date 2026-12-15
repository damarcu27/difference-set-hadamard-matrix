# Conjuntos de diferencias y matrices de Hadamard para la construcción de diseños combinatorios

![Tipo](https://img.shields.io/badge/tipo-software-blue)
![Tecnologías](https://img.shields.io/badge/Python-NumPy%20%7C%20Galois%20%7C%20SymPy-orange)
![Código](https://img.shields.io/badge/licencia-GPLv3-green)

🌐 🇬🇧 Versión en inglés: [README_en.md](README.md)

## Descripción del proyecto

Este repositorio contiene implementaciones en Python de diferentes construcciones y procedimientos de verificación relacionados con la teoría de conjuntos de diferencias y las matrices de Hadamard.

El objetivo principal es estudiar computacionalmente determinadas construcciones algebraicas y combinatorias, verificando sus propiedades mediante cálculos explícitos y generando los diseños de bloques incompletos y equilibrados (BIBD) asociados cuando se cumplen las condiciones correspondientes.

Los códigos se basan principalmente en las propiedades de los grupos aditivos de cuerpos finitos, los residuos de potencias y los caracteres cuadráticos.

---

## Contenido del repositorio

El proyecto se organiza en cuatro apartados principales.

### A. Verificación de conjuntos de diferencias

Se implementa una función que permite determinar si un subconjunto `D` de `Z_v` constituye un conjunto de diferencias con parámetros `(v, k, lambda)`.

El procedimiento consiste en:

1. Calcular todas las diferencias ordenadas `(x - y) mód v`, para elementos distintos `x` e `y` del conjunto D.
2. Construir el multiconjunto de diferencias.
3. Contabilizar la frecuencia de aparición de cada elemento no nulo de `Z_v`.
4. Comprobar que todos los elementos no nulos aparecen exactamente lambda veces.

Se utiliza la condición necesaria de que `k (k - 1) = lambda (v - 1)`.

La función devuelve:
- Un valor booleano que indica si se verifica la propiedad.
- El valor calculado de lambda.
- El contador de frecuencias.
- La lista de diferencias calculadas.

### B. Construcciones mediante potencias en cuerpos finitos

Se incluyen dos implementaciones basadas en construcciones algebraicas de conjuntos de diferencias.

#### B.1. Residuos cuadráticos

Se considera un cuerpo finito de orden `q`, donde `q = 4m - 1` y `m > 1`.

Se construye el conjunto de residuos cuadráticos no nulos, formado por los cuadrados de los elementos no nulos del cuerpo finito. A continuación, se verifica si este conjunto es un conjunto de diferencias con parámetros:

- `v = q`.
- `k = 2m - 1`.
- `lambda = m - 1`.

Cuando se confirma esta propiedad, se generan los bloques del diseño mediante las traslaciones aditivas del conjunto por todos los elementos del cuerpo finito.

#### B.2. Residuos bicuadráticos

Se implementa una construcción basada en las cuartas potencias no nulas de un cuerpo finito de orden `q = 4m² + 1`, donde `m` es un entero impar mayor que 1.

Se construye el conjunto formado por las cuartas potencias de los elementos no nulos del cuerpo finito.

El programa comprueba si este conjunto constituye un conjunto de diferencias con parámetros:

- `v = q`.
- `k = m²`.
- `lambda = (m² - 1) / 4`.

Si se verifica la propiedad, se construyen los bloques del diseño mediante las traslaciones del conjunto por todos los elementos del cuerpo.

En ambos casos, se comprueba previamente que el valor de q sea una potencia de primo, condición necesaria para trabajar con el correspondiente cuerpo finito.

### C. Construcciones de Paley y matrices de Hadamard

Este apartado contiene una implementación de las construcciones de matrices de Hadamard mediante los métodos de Paley de Tipo I y Tipo II.

En primer lugar, se comprueba que el parámetro q sea una potencia de un primo impar. Posteriormente, se construye la matriz de Jacobsthal utilizando el carácter cuadrático del cuerpo finito.

Este carácter permite distinguir entre los elementos nulos, los residuos cuadráticos no nulos y los elementos que no son residuos cuadráticos.

Según la congruencia de `q (mód 4)`, se aplica una de las siguientes construcciones:

- **Paley Tipo I:** cuando q es congruente con 3 módulo 4. Se obtiene una matriz de Hadamard de orden `q + 1`.
- **Paley Tipo II:** cuando q es congruente con 1 módulo 4. Se obtiene una matriz de Hadamard de orden `2(q + 1)`.

Una vez construida la matriz, se normaliza para conseguir que su primera fila y su primera columna estén formadas por elementos positivos.

Finalmente, cuando el orden de la matriz es múltiplo de 4, se obtiene un diseño de bloques balanceado (BIBD) con parámetros:

- `v = 4m - 1`.
- `k = 2m - 1`.
- `lambda = m - 1`.

Para ello, se elimina la primera fila y la primera columna de la matriz normalizada y se transforma la submatriz resultante en una matriz de incidencia binaria.

Cada fila de esta matriz determina un bloque del diseño.

---

## Requisitos e instalación

Los programas están desarrollados en Python y utilizan las siguientes bibliotecas:

- `numpy`: operaciones y manipulación de matrices.
- `galois`: construcción y operaciones en cuerpos finitos.
- `sympy`: comprobación de primalidad y factorización de enteros.
- `collections`: utilización de `Counter` para contabilizar las diferencias.

Para instalar las dependencias, ejecutar:

    pip install numpy galois sympy

Se recomienda utilizar Python 3.10 o una versión posterior.

---

## Ejecución de los programas

Cada apartado puede ejecutarse de manera independiente.

### A. Verificación de conjuntos de diferencias

Ejecutar:

    python conjuntos_diferencias.py

El programa solicita:

- El conjunto candidato `D`, introducido mediante números separados por comas.
- El valor del módulo `v`.

A continuación, muestra las diferencias calculadas, sus frecuencias y el resultado de la verificación.

### B.1. Residuos cuadráticos

Ejecutar:

    python residuos_cuadraticos.py

Se solicita un entero `r > 1`, que determina el orden del cuerpo mediante `q = 4r - 1`.

El programa comprueba si `q` es potencia de primo, construye los residuos cuadráticos no nulos y verifica la propiedad de conjunto de diferencias.

### B.2. Residuos bicuadráticos

Ejecutar:

    python residuos_bicuadraticos.py

Se solicita un entero impar `r > 1`. El programa calcula `q = 4r² + 1`, comprueba que sea primo y construye el conjunto de cuartas potencias no nulas.

Después verifica los parámetros del conjunto de diferencias y genera los bloques correspondientes cuando se cumple la propiedad.

### C. Construcciones de Paley

Ejecutar:

    python construccion_paley.py

Se solicita un entero `q > 3`, que debe ser potencia de un primo impar. En función de su congruencia módulo 4, se construye la matriz de Hadamard correspondiente. Posteriormente, se normaliza y se obtiene la matriz de incidencia del diseño asociado, junto con sus bloques.

---

## Estructura del repositorio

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

## Fundamentos matemáticos

Las implementaciones de este repositorio se apoyan en los siguientes conceptos:

- Grupos cíclicos y grupos aditivos de cuerpos finitos.
- Conjuntos de diferencias y multiconjuntos de diferencias.
- Residuos cuadráticos y cuartas potencias.
- Diseños de bloques balanceados (BIBD).
- Caracteres cuadráticos y matrices de Jacobsthal.
- Matrices de Hadamard.
- Construcciones de Paley de Tipo I y Tipo II.

El propósito de las implementaciones es proporcionar una herramienta computacional para comprobar las propiedades combinatorias de las construcciones estudiadas y visualizar los diseños que se obtienen a partir de ellas.

---

## Observaciones

- Los programas realizan verificaciones computacionales para los parámetros introducidos.
- La comprobación de que un número sea potencia de primo es necesaria antes de construir el cuerpo finito correspondiente.
- La generación explícita de todos los bloques y matrices puede requerir una cantidad considerable de memoria y tiempo para valores grandes de `q`.
- La verificación computacional permite comprobar ejemplos concretos, pero no sustituye las demostraciones matemáticas generales de los teoremas.

---

## Citación

Si utilizas estos códigos en trabajos académicos o de investigación cita el registro correspondiente de Zenodo. En este repositorio se incluye un archivo de citación (`CITATION.cff`) que proporciona los metadatos necesarios.

---

## Licencia

Este software se distribuye bajo la **Licencia Pública General de GNU versión 3.0 (GPLv3)**. Puede utilizarse, modificarse y redistribuirse de acuerdo con los términos especificados en el archivo `LICENSE`.

---

## Autoría

Proyecto desarrollado como parte de un estudio sobre construcción de biplanes mediante conjuntos de diferencias y matrices de Hadamard.

> **Daniel Martín-Cudero**  
>
> Departamento de Economía Financiera y Contabilidad,  
> Área de Didáctica de las Matemáticas,  
> Miembro del Grupo de Investigación Consolidado en Educación STEM (GIESTEM),  
> Universidad Rey Juan Carlos,  
> Madrid, España.
