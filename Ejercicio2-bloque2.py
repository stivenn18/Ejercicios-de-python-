#Escribe un programa que pida al usuario ingresar el precio de un producto y su categoría (A, B o C). El programa debe calcular el descuento según la categoría del producto y mostrar el precio final. Los descuentos son los siguientes:
#Para la categoría A, el descuento es del 10%
#Para la categoría B, el descuento es del 5%
#Para la categoría C, no hay descuento

precio = float(input("Ingrese el precio del producto: "))
categoria = input("Ingrese la categoría del producto (A, B o C): ")

descuento = 0

if categoria == "A":
    descuento = 0.1
elif categoria == "B":
    descuento = 0.05

precio_final = precio - (precio * descuento)

print("El precio final del producto es:", precio_final)

