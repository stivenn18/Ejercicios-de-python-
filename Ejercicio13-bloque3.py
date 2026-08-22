#Conteo de vocales: Escribe un algoritmo que solicite al usuario ingresar una cadena de texto y cuente y muestre la cantidad de vocales presentes.

texto = input("Ingrese una cadena de texto: ")
texto = texto.lower()  # Convertir a minúsculas para facilitar la comparación

contador = 0
indice = 0

while indice < len(texto):
    if texto[indice] in "aeiou":
        contador += 1
    indice += 1

print("La cantidad de vocales en el texto es:", contador)
