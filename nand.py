import random

class Perceptron:

    def __init__(self):
        self.w1 = random.uniform(-1,1)
        self.w2 = random.uniform(-1,1)
        self.bias = random.uniform(-1,1)

    def prediccion(self, x1, x2):
        resultado = self.w1 * x1 + self.w2 * x2 + self.bias

        if resultado >= 0:
            return 1
        else:
            return 0

    def train(self, tablaNand, rango_de_aprendizaje=0.1, generaciones=20):

        print("Pesos Iniciales")
        print("w1:", round(self.w1,2),
              "w2:", round(self.w2,2),
              "bias:", round(self.bias,2))

        for generacion in range(generaciones):
            for x1, x2, y_real in tablaNand:

                y_prediccion = self.prediccion(x1, x2)
                error = y_real - y_prediccion

                self.w1 += rango_de_aprendizaje * error * x1
                self.w2 += rango_de_aprendizaje * error * x2
                self.bias += rango_de_aprendizaje * error

            print(f"Generacion {generacion+1}: "
                  f"w1 = {round(self.w1,2)} "
                  f"w2 = {round(self.w2,2)} "
                  f"bias = {round(self.bias,2)}")


def prueba(perceptron, tablaNand):
    print("Resultados finales")

    for x1, x2, _ in tablaNand:
        resultado = perceptron.prediccion(x1, x2)
        print(f"{x1} NAND {x2} = {resultado}")


def main():

    # TABLA NAND
    tablaNand = [
        (0,0,1),
        (0,1,1),
        (1,0,1),
        (1,1,0)
    ]

    perceptron = Perceptron()

    perceptron.train(tablaNand, rango_de_aprendizaje=0.1, generaciones=15)

    prueba(perceptron, tablaNand)


if __name__ == "__main__":
    main()
