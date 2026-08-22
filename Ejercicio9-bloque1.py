#Escribe un algoritmo que reciba dos arreglos de números y determine si son iguales.

def num(arreglo1, arreglo2):
    if len(arreglo1) != len(arreglo2):
        return False
    for i in range(len(arreglo1)):
        if arreglo1[i] != arreglo2[i]:
            return False
    return True

# Ejemplo de uso
arreglo1 = [1, 2, 3, 4, 5]
arreglo2 = [1, 2, 3, 4, 5]
if num(arreglo1, arreglo2):
    print("Los arreglos son iguales.")
else:
    print("Los arreglos son diferentes.")
