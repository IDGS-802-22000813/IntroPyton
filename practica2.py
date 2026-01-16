import os

print("1. Suma \n2. Resta \n3. Multiplicacion \n4. Division \n5. Salir")

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: División entre cero"
    return a / b

opcion = int(input("Elija una opcion: "))

if opcion == 1:
    a = float(input("Numero1: "))
    b = float(input("Numero2: "))
    resultado_suma = sumar(a, b)
    print("El resultado de la suma es:", resultado_suma)

elif opcion == 2:
    a = float(input("Numero1: "))
    b = float(input("Numero2: "))
    resultado_resta = restar(a, b)
    print("El resultado de la resta es:", resultado_resta)

elif opcion == 3:
    a = float(input("Numero1: "))
    b = float(input("Numero2: "))
    resultado_multiplicacion = multiplicar(a, b)
    print("El resultado de la multiplicacion es:", resultado_multiplicacion)

elif opcion == 4:
    a = float(input("Numero1: "))
    b = float(input("Numero2: "))
    resultado_division = dividir(a, b)
    print("El resultado de la division es:", resultado_division)

elif opcion == 5:
    print("Saliendo del programa...")

else:
    print("Opcion invalida")