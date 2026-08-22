#Números pares e impares: Escribe un algoritmo que solicite al usuario ingresar números enteros y cuente y muestre la cantidad de números pares e impares ingresados hasta que el usuario ingrese 0.

cantidad_pares = 0
cantidad_impares = 0

numero = int(input("Ingrese un número entero (0 para salir): "))

while numero != 0:
    if numero % 2 == 0:
        cantidad_pares += 1
    else:
        cantidad_impares += 1

    numero = int(input("Ingrese un número entero (0 para salir): "))

print("Cantidad de números pares:", cantidad_pares)
print("Cantidad de números impares:", cantidad_impares)
