base=int(input("ingrese la base:"))
exponente=int(input("ingrese el exponente:"))
resultado=1
contador=0
while contador < exponente:
    resultado *= base
    contador += 1
    print("el resultado de",base,"elevado a la",exponente,"es:",resultado)
