#Calculadora de potencias: Escribe un algoritmo que solicite al usuario ingresar dos números enteros, base y exponente, y calcule la potencia correspondiente.

base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese el exponente: "))

resultado = 1
contador = 0

while contador < exponente:
    resultado *= base
    contador += 1

print("El resultado de", base, "elevado a la", exponente, "es:", resultado)
