cadena = input("ingrese un texto:")
inversion = ""
i =len(cadena)-1
while i >= 0:
    inversion += cadena[i]
    i -= 1
    print("la cadena del texto es:",inversion)