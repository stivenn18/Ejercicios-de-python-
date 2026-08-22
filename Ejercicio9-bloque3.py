#Suma de dígitos: Escribe un algoritmo que solicite al usuario ingresar un número entero y sume todos sus dígitos.

numero = int(input("Ingrese un número entero: "))

suma = 0

while numero != 0:
    digito = numero % 10
    suma += digito
    numero //= 10              

print("La suma de los dígitos es:", suma)
#calculamos el último dígito del número utilizando el operador de módulo % con base 10. 
# Luego, agregamos ese dígito a la variable suma. 
# Después, dividimos el número entre 10 utilizando el operador de división entera // para eliminar el último dígito.