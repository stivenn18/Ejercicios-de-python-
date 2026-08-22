#Escribe un programa que pida al usuario ingresar su usuario y contraseña. Si el usuario y contraseña son correctos (por ejemplo, "usuario" y "contraseña"), imprimir "Acceso concedido".
#Si el usuario es correcto pero la contraseña es incorrecta, imprimir "Contraseña incorrecta". 
#Si el usuario es incorrecto, imprimir "Usuario incorrecto".
usuario=("santiago")
contraseña=("9090")
usuario = input("Ingrese su usuario: ")
contraseña = input("Ingrese su contraseña: ")

if usuario == "usuario" and contraseña == "contraseña":
    print("Acceso concedido")
elif usuario == "usuario" and contraseña != "contraseña":
    print("Contraseña incorrecta")
elif usuario != "usuario":
    print("Usuario incorrecto")


