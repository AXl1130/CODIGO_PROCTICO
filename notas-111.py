#     Ejercicio 1: 
#  Escriba un programa que reciba una lista de notas (de 1 a 10) y que retorne el promedio de las notas.

print("BIENVENIDO AL PROGRAMA DONDE PUEDES VER EL PROMEDIO DE LA NOTAS DE LOS ESTUDIANTES")

promedio=0
for i in range (0,10):
    i=int(input(f"digite la nota del estudiante  {i+1} : "))
    promedio+=i
print(promedio)
promedioTOTAL=promedio/10
print(f"El promedio de las notas de los estudiantes es : {promedioTOTAL}")









