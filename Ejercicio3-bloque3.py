#Conteo regresivo: Escribe un algoritmo que realice un conteo regresivo desde un número ingresado por el usuario hasta 0.

numero = int(input("Ingrese un número entero: "))

if numero < 0:
    print("El número debe ser no negativo.")
else:
    while numero >= 0:
        print(numero)
        numero -= 1
