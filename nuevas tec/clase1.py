test = "inicia el programa"
print(test) #imprime en pantalla
edad = input("Ingrese su edad: ")
edad = int(edad)
print(type(edad))

#conversiones
#edad = int(edad)

#condicionales
# (7 > 9) False
#("Hola" == "Hola") True
if (7 < 9):
    print("Se cumplio el IF")
elif("Hola" == "Hola"):
    print("Otra condicion")
else:
    print("No se cumplio")
    
print("Tablas de verdad")
if edad < 18:
    print("Bebe")
elif edad > 25:
    print("Adulto")
else:
    print("Anciano")       

