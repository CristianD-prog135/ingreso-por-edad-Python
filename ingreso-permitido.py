#1er Paso: Solicitar al usuario que ingrese la edad del cliente

edad_cliente = int(input("Por favor, ingrese la edad del cliente: "))



#2do Paso: Verificar si la edad ingresada es la apta para ingresar a la discoteca

permitido = True if edad_cliente >=18 else False



#3er Paso: Mostrar al usuario los resultados de la verificacion (apto o no)

if permitido:
    print("El cliente es apto para ingresar a la discoteca.")
else:
    print("El cliente no es apto para ingresar a la discoteca.")    