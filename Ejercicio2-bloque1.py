#Escribe un algoritmo que reciba un arreglo de números y encuentre el número que más se repite.

from collections import Counter

def numero_mas_repetido(arreglo):
    contador = Counter(arreglo)
    numero_mas_comun = contador.most_common(1)[0][0]
    return numero_mas_comun

# Ejemplo de uso
numeros = [1, 2, 3, 4, 5, 2, 3, 2, 1, 2, 4, 2]
numero_repetido = numero_mas_repetido(numeros)
print("El número que más se repite es:", numero_repetido)
