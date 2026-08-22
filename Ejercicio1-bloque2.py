#Escribe un programa que pida al usuario su peso y estatura y calcule su índice de masa corporal (IMC). Luego, imprime en pantalla si su peso está por debajo del peso normal, en el rango normal o por encima del peso normal según los siguientes criterios:
#Si el IMC es menor a 18.5, imprimir "Bajo peso"
#Si el IMC está entre 18.5 y 24.9, imprimir "Peso normal"
#Si el IMC está entre 25 y 29.9, imprimir "Sobrepeso"
#Si el IMC es mayor o igual a 30, imprimir "Obesidad"

def calcular_imc(peso, estatura):
    imc = peso / (estatura ** 2)
    return imc

peso = float(input("Ingrese su peso en kg: "))
estatura = float(input("Ingrese su estatura en metros: "))

imc = calcular_imc(peso, estatura)

if imc < 18.5:
    print("Bajo peso")
elif 18.5 <= imc <= 24.9:
    print("Peso normal")
elif 25 <= imc <= 29.9:
    print("Sobrepeso")
else:
    print("Obesidad")
