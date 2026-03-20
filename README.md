# 🧠 Perceptrón: Compuertas Lógicas AND, OR y NAND

## 📌 Descripción del proyecto

Este proyecto implementa un modelo de **Perceptrón simple** en Python, el cual es capaz de aprender y reproducir el comportamiento de compuertas lógicas básicas:

* AND
* OR
* NAND

El perceptrón es un algoritmo de aprendizaje supervisado que permite realizar **clasificación binaria**, ajustando sus pesos mediante el error entre la predicción y el valor real.

---

## 🎯 Objetivo

Comprender el funcionamiento del perceptrón mediante su implementación desde cero y aplicarlo en la resolución de problemas básicos de lógica booleana.

---

## ⚙️ Funcionamiento del perceptrón

El modelo realiza una combinación lineal de las entradas:

```
y = w1 * x1 + w2 * x2 + bias
```

Posteriormente, aplica una función de activación:

* Si el resultado ≥ 0 → salida = 1
* Si el resultado < 0 → salida = 0

Durante el entrenamiento, los pesos se ajustan con la siguiente regla:

```
error = y_real - y_prediccion
```

```
w = w + (learning_rate * error * x)
bias = bias + (learning_rate * error)
```

---

## 📂 Estructura del proyecto

```
perceptron/
│
├── Perceptron_AND.py
├── Perceptron_OR.py
├── Perceptron_NAND.py
└── README.md
```

---

## 🧪 Compuertas implementadas

### 🔹 AND

| x1 | x2 | Resultado |
| -- | -- | --------- |
| 0  | 0  | 0         |
| 0  | 1  | 0         |
| 1  | 0  | 0         |
| 1  | 1  | 1         |

👉 Solo devuelve 1 cuando ambas entradas son 1.

---

### 🔹 OR

| x1 | x2 | Resultado |
| -- | -- | --------- |
| 0  | 0  | 0         |
| 0  | 1  | 1         |
| 1  | 0  | 1         |
| 1  | 1  | 1         |

👉 Devuelve 1 si al menos una entrada es 1.

---

### 🔹 NAND

| x1 | x2 | Resultado |
| -- | -- | --------- |
| 0  | 0  | 1         |
| 0  | 1  | 1         |
| 1  | 0  | 1         |
| 1  | 1  | 0         |

👉 Es la negación del AND (NOT AND).

---

## 🚀 Cómo ejecutar

1. Clonar el repositorio:

```
git clone https://github.com/tu-usuario/perceptron.git
```

2. Entrar al directorio:

```
cd perceptron
```

3. Ejecutar cualquier archivo:

```
python Perceptron_AND.py
```

```
python Perceptron_OR.py
```

```
python Perceptron_NAND.py
```

---

## 📊 Ejemplo de salida

```
Resultados finales
0 AND 0 = 0
0 AND 1 = 0
1 AND 0 = 0
1 AND 1 = 1

```

0 OR 0 = 0
0 OR 1 = 1
1 OR 0 = 1
1 OR 1 = 1

```

0 NAND 0 = 1
0 NAND 1 = 1
1 NAND 0 = 1
1 NAND 1 = 0

---

## 🧠 Aprendizajes obtenidos

* Implementación de un perceptrón desde cero
* Uso del algoritmo de aprendizaje supervisado
* Ajuste de pesos mediante descenso de error
* Comprensión de compuertas lógicas
* Relación entre álgebra lineal y machine learning

---

## ⚠️ Limitaciones

El perceptrón simple solo puede resolver problemas **linealmente separables**, por lo que no puede aprender funciones como:

* ❌ XOR

---

## 👨‍💻 Autor

* Nombre: JUAN ALEXIS VELAZQUEZ SOTO
* Carrera: Ingeniería en Sistemas Computacionales
* Materia: Fundamentos de Programación

---

## 📌 Nota

Este proyecto tiene fines educativos y está diseñado para comprender los fundamentos del aprendizaje automático y la lógica computacional.
