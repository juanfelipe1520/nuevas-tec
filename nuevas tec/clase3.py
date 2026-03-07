import pandas as pd
inventario = [] #Lista

inventario = ["Fresas", "Banano", "Uva"]

for i in inventario:
    print(i)

    print(inventario[1]) #Banano
    inventario.append("Mora") #Agrega un elemento al final de la lista
    print(inventario)
    inventario.pop() #Elimina el ultimo elemento de la lista
    inventario.pop(1) 
    print(inventario)
    inventario.insert(0, "Mango")
    inventario[1] = 123
    print(inventario)

    frutas = pd.Series(["Fresas", "Uva", "Mora"])
    print(frutas.head(2)) #primeras lineas
    print(frutas.describe()) 
    print(frutas.info())

    print("===TUPLAS===")
    numeros =(1, 2, 3,)
    print(numeros)

    print("===DICCIONARIOS===")
    productos = {"nombre": "Norma",
                "precio": 20000.00,
                "cantidad": 30}
print(productos["precio"])
productos["descripcion"] = "Colores" #Agrega
productos["descripcion"] = "Caja Colores" #Modifica
print(productos.get("stock", "No existe"))