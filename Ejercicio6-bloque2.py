#Escribe un programa que pida al usuario ingresar su edad y si tiene o no tarjeta de descuento.
#Si el usuario es mayor o igual a 18 años y tiene tarjeta de descuento, el precio de la entrada es de $150.
#Si el usuario es mayor o igual a 18 años y no tiene tarjeta de descuento, el precio de la entrada es de $200. 
#Si el usuario es menor de 18 años, el precio de la entrada es de $120. Imprime en pantalla el precio final de la entrada.

edad = int(input("Ingrese su edad: "))
tarjeta_descuento = input("¿Tiene tarjeta de descuento? (sí/no): ")

if edad >= 18:
    if tarjeta_descuento.lower() == "sí" or tarjeta_descuento.lower() == "si":
        precio_entrada = 150
    else:
        precio_entrada = 200
else:
    precio_entrada = 120

print("El precio de la entrada es:", precio_entrada)
