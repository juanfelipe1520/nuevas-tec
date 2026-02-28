num = int(input("Ingrese un numero: "))
print("imprimiendo la tabla del", num)
for i in range(1, 11):
   resultado = num * i
   print(f"{num} x {i} = {resultado}")

contador = 0
while(contador < 11):
    print("Imprimiendo while")
    print("Este es mi contador", contador)
    contador += 1