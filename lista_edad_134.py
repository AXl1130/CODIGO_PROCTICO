"""
Ejercicio 3: Escribir programa que reciba una lista de edades e imprima:
1.Si todas las edades son mayores a 18 años.
2.Promedio de edades.
3.Cuentas edades son menores de 18 años.
4.Cuentas edades estan entre 18 y 60 años.
5.Cuentas edades son mayores a 60 años.
6.Edad minima encontrada.
7.Edad maxima encontrada.
8.¿Cuantas veces se repite cada edad.?
9.Edad que mas se repite.
10.Edad que menos se repite.
"""

print("BIENVENODOS AL PROGRAMA ")
lista = int(input("escribe el tamaño de la lista de edad."))
edades = []
edadmayor = 0
edadpromedio = 0
cuanta_edad_menor = 0
cuanta_edad_entre = 0
cuanta_edad_mayor60 = 0
edad_minima = 0
edad_maxima = 0
edad_mas_repetida = 0
edad_menos_repetida = 0
conteo = 0

for i in range(0, lista):
    edad = int(input(f"escribe la edad de la persona {i+1}:  "))
    edades.append(edad)
    conteo+=1


# del 1 al 7
for edad in edades:
    if edad > 18:
        edadmayor+=1
    if edad < 18:
        cuanta_edad_menor+=1
    if edad > 60 :
        cuanta_edad_mayor60+=1    
    if edad > 18 and edad < 60 :
        cuanta_edad_entre+=1  


suma=0
for numero in edades:
    suma+=numero

edadpromedio = suma/conteo

# del 8 al 10


from collections import Counter
frecuencia_edades = Counter(edades)
 # frecuencia de las edades
edad_mas_repetida = frecuencia_edades.most_common(1)[0][0]
 # la edad que mas se repite
edad_menos_repetida = min(frecuencia_edades, key=frecuencia_edades.get)


print("""


""")
# 1.Si todas las edades son mayores a 18 años.
print(f"las edades mayores a 18 años son : {edadmayor}")
# 2.Promedio de edades.
print(f"el promedio entre las edades es : {edadpromedio}")
# 3.Cuantas edades son menores de 18 años.
print(f"el numero de edad menor a 18 es : {cuanta_edad_menor}")
# 4.Cuentas edades estan entre 18 y 60 años.
print(f"el numero de edades entre 18 y 60 es : {cuanta_edad_entre}")
# 5.Cuentas edades son mayores a 60 años.
print(f"las edades mayores a 60 años son : {cuanta_edad_mayor60}")
# 6.Edad minima encontrada.
edad_minima = min(edades)      
print(f"la edad minima encontrada es : {edad_minima}  ") 
# 7.Edad maxima encontrada.
edad_maxima = max(edades)
print(f"la edad maxima encontrada es {edad_maxima}  ")   
# 8.¿Cuantas veces se repite cada edad.?
print(" frecuencias en la que se repite cada edad: ")
for edad , frecuencia in frecuencia_edades.items():
   print(f"edad {edad} : {frecuencia} veces")
# 9. la edad que mas se repite
print(f"La edad que más se repite es : {edad_mas_repetida} ")
# 10.Edad que menos se repite.    
print(f"La edad que menos se repite : {edad_menos_repetida}   ")
