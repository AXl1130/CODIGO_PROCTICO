#Ejercicio 2:
#Escribir un programa que reciba dos numeros e imprima el resultado de aplicar todos los operadores de comparación y aritmeticos sobre ellos.

print("BIENVENIDO AL PROGRAMA DONDE SE APLICA LOS OPERADORES DE COMPARACION  ARITMETICOS")
numeroA=int(input("escribe un numero  : "))
numeroB=int(input("escribe un numero  : "))


print("OPERADORES DE COMPARACION")
if numeroA == numeroB:
     print(f"{numeroA} es igual  a {numeroB}")
else:
     print(f"{numeroA} no es igual  a {numeroB}")
if numeroA != numeroB:
     print(f"{numeroA} es diferente a {numeroB}")
else:
     print(f"{numeroA} no es diferente a {numeroB}")
if numeroA > numeroB:
     print(f"{numeroA} es mayor a {numeroB}")
else:
     print(f"{numeroA} no es mayor a {numeroB}")
if numeroA < numeroB:
     print(f"{numeroA} es menor a {numeroB}")
else:
     print(f"{numeroA} no menor a {numeroB}")
if numeroA >= numeroB:
     print(f"{numeroA} es mayor igual  a {numeroB}")
else:
     print(f"{numeroA} no es mayor igual  a {numeroB}")
if numeroA <= numeroB:
     print(f"{numeroA} es menor igual  a {numeroB}")
else:
     print(f"{numeroA} no es menor igual  a {numeroB}")

print("OPERADORES ARITMETICOS")

print( f"{numeroA}+{numeroB} = {numeroA+numeroB}  suma ")
print( f"{numeroA}-{numeroB} = {numeroA-numeroB}  resta ")
print( f"{numeroA}*{numeroB} = {numeroA*numeroB}  multiplicacion ")
print( f"{numeroA}/{numeroB} = {numeroA/numeroB}  division")
print( f"{numeroA}%{numeroB} = {numeroA//numeroB} division entera")
print( f"{numeroA}^{numeroB} = {numeroA**numeroB} ponenciacion")