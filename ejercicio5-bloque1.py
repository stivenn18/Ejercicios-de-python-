#Escribe un algoritmo que reciba un arreglo de números y determine si la suma de los elementos es par o impar.

def determinar_suma_par_impar(arreglo):
    suma = sum(arreglo)
    if suma % 2 == 0:
        return "par"
    else:
        return "impar"

# Ejemplo de uso
numeros = [1, 2, 3, 4, 5]
resultado = determinar_suma_par_impar(numeros)
print("La suma de los elementos es", resultado)
