"""
Programa para calcular el área de diferentes figuras geométricas.
El usuario puede elegir entre calcular el área de un rectángulo, triángulo o círculo.
"""

import math


def calcular_area_rectangulo(ancho: float, alto: float) -> float:
    """
    Calcula el área de un rectángulo.

    Args:
        ancho (float): Ancho del rectángulo
        alto (float): Alto del rectángulo

    Returns:
        float: Área del rectángulo
    """
    return ancho * alto


def calcular_area_triangulo(base: float, altura: float) -> float:
    """
    Calcula el área de un triángulo.

    Args:
        base (float): Base del triángulo
        altura (float): Altura del triángulo

    Returns:
        float: Área del triángulo
    """
    return (base * altura) / 2


def calcular_area_circulo(radio: float) -> float:
    """
    Calcula el área de un círculo.

    Args:
        radio (float): Radio del círculo

    Returns:
        float: Área del círculo
    """
    return math.pi * (radio ** 2)


def main():
    print("Calculadora de Áreas")
    print("--------------------")
    print("1. Rectángulo")
    print("2. Triángulo")
    print("3. Círculo")
    print("4. Salir")

    while True:
        try:
            opcion = int(input("\nSeleccione una opción (1-4): "))

            if opcion == 1:
                ancho = float(input("Ingrese el ancho del rectángulo: "))
                alto = float(input("Ingrese el alto del rectángulo: "))
                area = calcular_area_rectangulo(ancho, alto)
                print(f"El área del rectángulo es: {area:.2f}")

            elif opcion == 2:
                base = float(input("Ingrese la base del triángulo: "))
                altura = float(input("Ingrese la altura del triángulo: "))
                area = calcular_area_triangulo(base, altura)
                print(f"El área del triángulo es: {area:.2f}")

            elif opcion == 3:
                radio = float(input("Ingrese el radio del círculo: "))
                area = calcular_area_circulo(radio)
                print(f"El área del círculo es: {area:.2f}")

            elif opcion == 4:
                print("¡Hasta luego!")
                break

            else:
                print("Opción no válida. Por favor, intente de nuevo.")

        except ValueError:
            print("Error: Por favor ingrese un número válido.")


if __name__ == "__main__":
    main()
