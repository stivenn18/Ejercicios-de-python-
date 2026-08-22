#Calculadora básica: Escribe un algoritmo que funcione como una calculadora básica, solicitando al usuario ingresar dos números y la operación deseada (+, -, *, /) y mostrando el resultado.

while True:
    numero1 = float(input("Ingrese el primer número: "))
    numero2 = float(input("Ingrese el segundo número: "))
    operacion = input("Ingrese la operación (+, -, *, /): ")

    # Realizar la operación y mostrar el resultado
    if operacion == "+":
        resultado = numero1 + numero2
    elif operacion == "-":
        resultado = numero1 - numero2
    elif operacion == "*":
        resultado = numero1 * numero2
    elif operacion == "/":
        if numero2 != 0:
            resultado = numero1 / numero2
        else:
            print("Error: No se puede dividir entre cero.")
            continue  # Volver al inicio del ciclo principal
    else:
        print("Error: Operación no válida.")
        continue  # Volver al inicio del ciclo principal

    print("El resultado es:", resultado)

    # Preguntar al usuario si desea hacer otra operación
    respuesta = input("¿Desea hacer otra operación? (s/n): ")
    if respuesta.lower() != "s":
        break  # Salir del ciclo principal

print("Fin del programa.")
