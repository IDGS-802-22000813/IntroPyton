# Pedir al usuario que ingrese 20 numeros repetidos y sin repetir los alamacene
# en una lista y luego muestre la lista ordenada de menor a mayor.
# tambien nos diga cuantos son repetidos y cuantas veces se repiten
# separarlos entre pares e inpares




numeros = []
for i in range(20):
    num = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(num)


numeros_ordenados = sorted(numeros)

print("\nLista ordenada de menor a mayor:")
print(numeros_ordenados)


print("\nConteo de números repetidos:")
repetidos = {}
for num in numeros:
    if numeros.count(num) > 1:  
        repetidos[num] = numeros.count(num)

if repetidos:
    for num, veces in repetidos.items():
        print(f"El número {num} se repite {veces} veces")
else:
    print("No hay números repetidos")


pares = [n for n in numeros_ordenados if n % 2 == 0]
impares = [n for n in numeros_ordenados if n % 2 != 0]

print("\nNúmeros pares:")
print(pares)

print("\nNúmeros impares:")
print(impares)