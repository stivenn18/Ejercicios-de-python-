#Números primos: Escribe un algoritmo que solicite al usuario ingresar un número y determine si es primo o no utilizando un bucle while.

numero = int(input("Ingrese un número entero: "))

if numero <= 1:
    print("El número debe ser mayor que 1.")
else:
    es_primo = True
    divisor = 2

    while divisor <= numero // 2:
        if numero % divisor == 0:
            es_primo = False
            break
        divisor += 1

    if es_primo:
        print("El número es primo.")
    else:
        print("El número no es primo.")
