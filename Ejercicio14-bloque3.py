#Ordenamiento de números: Escribe un algoritmo que solicite al usuario ingresar una serie de números enteros y los ordene de menor a mayor

numeros = input("Ingrese una serie de números enteros separados por espacios: ")
numeros = numeros.split()  

# Convertir los números a enteros
for i in range(len(numeros)):
    numeros[i] = int(numeros[i])


indice_actual = 0
while indice_actual < len(numeros):
    indice_menor = indice_actual
    indice_comparacion = indice_actual + 1

    while indice_comparacion < len(numeros):
        if numeros[indice_comparacion] < numeros[indice_menor]:
            indice_menor = indice_comparacion
        indice_comparacion += 1

    numeros[indice_actual], numeros[indice_menor] = numeros[indice_menor], numeros[indice_actual]
    indice_actual += 1

print("Los números ordenados de menor a mayor son:", numeros)
