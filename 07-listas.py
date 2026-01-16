lista1=["Dario", 33, 9, 5, True, "German", 20.8]
print(lista1)
print(list[:])
print(list[2])
print(list[-1])
print(list[0:3])
print(list[3:])

lista1.oppend("Vargas")
print(lista1)

lista1.insert("Uno", 1.1, False)
print(lista1)

lista1.remove(33)
print(lista1)
lista1.pop()
print(lista1)

lista2=["Tres", "Cuatro"]
lista3=lista1+lista2
print(lista3)

print(lista2*4)
lista4=[2,1,5,4,3]
print(lista4)
lista4.short()
print(lista4.sort())


