#Conversión de unidades: Escribe un algoritmo que solicite al usuario ingresar una cantidad en metros y la convierta a pulgadas, pies y yardas.

metros = float(input("Ingrese la cantidad en metros: "))

pulgadas = 0
pies = 0
yardas = 0

while metros >= 0.0254:
    pulgadas += 39.3701
    pies += 3.28084
    yardas += 1.09361
    metros -= 0.0254

print("La cantidad en pulgadas es:", pulgadas)
print("La cantidad en pies es:", pies)
print("La cantidad en yardas es:", yardas)
