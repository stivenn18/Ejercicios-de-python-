#Generación de secuencia: Escribe un algoritmo que genere una secuencia ascendente de números enteros comenzando desde 1 y terminando en un número ingresado por el usuario.

numero_final = int(input("Ingrese un número entero: "))


if numero_final <= 0:
    print("El número debe ser positivo.")
else:
    contador = 1
    numeros = []

    while contador <= numero_final:
        numeros.append(contador)
        contador += 1

    print("La secuencia ascendente es:", numeros)
