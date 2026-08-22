#Escribe un programa que pida al usuario ingresar una calificación numérica de un examen (entre 0 y 100). El programa debe imprimir la calificación en letras según los siguientes criterios:
#Si la calificación es mayor o igual a 90, imprimir "A"
#Si la calificación está entre 80 y 89, imprimir "B"
#Si la calificación está entre 70 y 79, imprimir "C"
#Si la calificación está entre 60 y 69, imprimir "D"
#Si la calificación es menor a 60, imprimir "F"

calificacion = int(input("Ingrese la calificación del examen (entre 0 y 100): "))

if calificacion >= 90:
    print("A")
elif calificacion >= 80:
    print("B")
elif calificacion >= 70:
    print("C")
elif calificacion >= 60:
    print("D")
else:
    print("F")
