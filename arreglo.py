n = int(input("ingrese el tamaño del arreglo:"))
arreglo = []
for i in range(0,n,1):
    elemento = input(f"ingrese el elemento {i+1}:")
    arreglo.append(elemento)

for j in range(0,n,1):
 print(arreglo[j])