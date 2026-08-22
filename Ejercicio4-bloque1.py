#Escribe un algoritmo que reciba un arreglo de números y encuentre el número más grande y el número más pequeño.

def encontrar_maximo_minimo(arreglo):
    maximo = arreglo[0]
    minimo = arreglo[0]
    for num in arreglo:
        if num > maximo:
            maximo = num
        if num < minimo:
            minimo = num
    return maximo, minimo

# Ejemplo de uso
numeros = [1, 5, 2, 4, 3]
maximo, minimo = encontrar_maximo_minimo(numeros)
print("El número más grande es:", maximo)
print("El número más pequeño es:", minimo)
