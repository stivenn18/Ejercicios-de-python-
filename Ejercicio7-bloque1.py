#Escribe un algoritmo que reciba un arreglo de números y determine si todos los elementos son iguales.

def determinar_elementos_iguales(arreglo):
    primer_elemento = arreglo[0]
    for num in arreglo[1:]:
        if num != primer_elemento:
            return False
    return True

# Ejemplo de uso
numeros = [1, 1, 1, 1, 1]
if determinar_elementos_iguales(numeros):
    print("Todos los elementos son iguales")
else:
    print("No todos los elementos son iguales")
