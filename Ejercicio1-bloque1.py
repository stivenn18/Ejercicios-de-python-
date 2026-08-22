#Escribe un algoritmo que reciba un arreglo de números y determine si está ordenado de manera ascendente.

def esta_ordenado_ascendente(arreglo):
    for i in range(len(arreglo) - 1):
        if arreglo[i] > arreglo[i + 1]:
            return False
    return True

# Ejemplo de uso
numeros = [1, 2, 3, 4, 5]
if esta_ordenado_ascendente(numeros):
    print("El arreglo está ordenado de manera ascendente")
else:
    print("El arreglo no está ordenado de manera ascendente")
