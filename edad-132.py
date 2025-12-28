"""
Ejercicio 2: Crear algoritmo que reciba la edad 
de dos personas y retorne Verdadero solo si una de las dos personas es mayor de edad.
"""

edad1=int(input("escribe la edad : "))
edad2=int(input("escribe la edad : "))

if edad1>=18 or edad2>=18: print("verdadero, una de las dos personas es mayor de edad.")
else:print("son menores de edad")