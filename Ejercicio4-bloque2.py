#Escribe un programa que pida al usuario ingresar tres longitudes (lados) de un triángulo y determine si es un triángulo equilátero, isósceles o escaleno. Imprime en pantalla la clasificación del triángulo según los siguientes criterios:
#Si todos los lados son iguales, imprimir "Triángulo equilátero"
#Si dos lados son iguales, imprimir "Triángulo isósceles"
#Si todos los lados son diferentes, imprimir "Triángulo escaleno”

lado1 = float(input("Ingrese la longitud del primer lado: "))
lado2 = float(input("Ingrese la longitud del segundo lado: "))
lado3 = float(input("Ingrese la longitud del tercer lado: "))

if lado1 == lado2 == lado3:
    print("Triángulo equilátero")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print("Triángulo isósceles")
else:
    print("Triángulo escaleno")
