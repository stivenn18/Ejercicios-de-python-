#Suma de números: Escribe un algoritmo que solicite al usuario ingresar números enteros positivos y sume todos los números hasta que el usuario ingrese un número negativo.

numeros = []
suma = 0

while True:
    num = int(input("Ingrese un numero entero positivo (ingrese un número negativo para terminar): "))
    if num >= 0:
        numeros.append(num)
    else:
        break

for i in numeros:
    suma += i

print("La suma de los numeros ingresados es:", suma)
