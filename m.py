filas = int(input("ingrese la cantidadad de filas del matriz"))
columnas = int(input("ingrese la cantidad de columna del matriz"))

matriz = []

for i in range (0,columnas,1):
        columna = []
        for j in range (0,filas,1):
                
         elementos = int(input(f"ingrese el elemento en la posicion fila {i},  {j}:"))
        columna.append(elementos)
        matriz.append(columna)

        for i in range (0,columnas,1):
             for j in range (0,filas,1):
                  print (matriz[i][j])