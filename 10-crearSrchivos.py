from io import open
import math

lectura=""

texto=open("archivo.txt")
lectura=texto.readline()
print(type(lectura))
print(lectura)
for i in lectura:
    print(i)
    texto.close()

    

