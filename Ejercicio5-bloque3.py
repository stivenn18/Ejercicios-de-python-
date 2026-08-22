#Adivina el número: Escribe un algoritmo en el que la computadora "adivine" el número que está pensando el usuario utilizando preguntas y comparaciones.

# Definir los límites inferior y superior del rango de números
limite_inferior = 1
limite_superior = 100

# Inicializar las variables de adivinanza y respuesta del usuario
adivinanza = (limite_inferior + limite_superior) // 2
respuesta = ""

# Iniciar el juego de adivinanza
print("Piensa en un número del", limite_inferior, "al", limite_superior)
print("Responde 'menor' si tu número es menor, 'mayor' si es mayor, o 'igual' si adiviné.")

# Ciclo de adivinanza
while respuesta != "igual":
    respuesta = input("¿Es tu número " + str(adivinanza) + "? ")
    
    if respuesta == "menor":
        limite_superior = adivinanza - 1
    elif respuesta == "mayor":
        limite_inferior = adivinanza + 1
    elif respuesta != "igual":
        print("Respuesta inválida. Por favor, responde 'menor', 'mayor' o 'igual'.")
    
    if limite_inferior > limite_superior:
        print("¡No has dicho la verdad! No existe un número que cumpla tus respuestas.")
        break
    
    adivinanza = (limite_inferior + limite_superior) // 2

# Mostrar el número adivinado
if respuesta == "igual":
    print("¡Adiviné! Tu número es", adivinanza)
