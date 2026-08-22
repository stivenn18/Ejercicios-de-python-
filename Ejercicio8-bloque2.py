#Escribe un programa que pida al usuario ingresar tres calificaciones y calcule el promedio. Luego, imprime en pantalla si el alumno aprobó o reprobó según los siguientes criterios:
#Si el promedio es mayor o igual a 70, imprimir "Aprobado"
#Si el promedio es menor a 70, imprimir "Reprobado"

calificacion1 = float(input("Ingrese la primera calificación: "))
calificacion2 = float(input("Ingrese la segunda calificación: "))
calificacion3 = float(input("Ingrese la tercera calificación: "))

# Calcular el promedio
promedio = (calificacion1 + calificacion2 + calificacion3) / 3

# Imprimir el promedio
print("El promedio es:", promedio)

# Determinar si el alumno aprobó o reprobó
if promedio >= 70:
    print("Aprobado")
else:
    print("Reprobado")
