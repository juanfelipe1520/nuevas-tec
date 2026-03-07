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
