#Escribe un algoritmo que reciba un arreglo de números y encuentre la mediana.

def encontrar_mediana(arreglo):
    arreglo_ordenado = sorted(arreglo)
    n = len(arreglo_ordenado)
    if n % 2 == 0:
        indice_medio1 = n // 2
        indice_medio2 = indice_medio1 - 1
        mediana = (arreglo_ordenado[indice_medio1] + arreglo_ordenado[indice_medio2]) / 2
    else:
        indice_medio = n // 2
        mediana = arreglo_ordenado[indice_medio]
    return mediana

# Ejemplo de uso
numeros = [1, 3, 2, 5, 4]
mediana = encontrar_mediana(numeros)
print("La mediana es:", mediana)
