#Cálculo del factorial: Escribe un algoritmo que solicite al usuario ingresar un número y calcule su factorial utilizando un bucle while.

numero = int(input("Ingrese un número entero: "))


if numero < 0:
    print("El número debe ser no negativo.")
else:
    factorial = 1
    while numero > 0:
        factorial *= numero
        numero -= 1

    print("El factorial del número es:", factorial)
