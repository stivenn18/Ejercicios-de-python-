#Escribe un programa que pida al usuario ingresar una temperatura en grados Celsius y lo convierta a grados Fahrenheit. Luego, imprime en pantalla si la temperatura es fría, templada o cálida según los siguientes criterios:
#Si la temperatura es menor a 10 grados Celsius, imprimir "Temperatura fría"
#Si la temperatura está entre 10 y 25 grados Celsius, imprimir "Temperatura templada"
#Si la temperatura es mayor a 25 grados Celsius, imprimir "Temperatura cálida"

temperatura_celsius = float(input("Ingrese la temperatura en grados Celsius: "))


temperatura_fahrenheit = (temperatura_celsius * 9/5) + 32

print("La temperatura en grados Fahrenheit es:", temperatura_fahrenheit)

if temperatura_celsius < 10:
    print("Temperatura fría")
elif 10 <= temperatura_celsius <= 25:
    print("Temperatura templada")
else:
    print("Temperatura cálida")

