from collections import Counter

edades = []

lista = int (input("escribe el tamaño de la lista... "))

for i in range(0,lista):
    edad = int( input(f"escribe la edad de la persona {i+1} : "))
    edades.append(edad)

frecuencia_edades = Counter(edades) # contar las edades
edades_repetidad = frecuencia_edades.most_common(1) [0] [0] # contar la edad que mas se repite
edad_menos_repetidad = min(frecuencia_edades, key=frecuencia_edades.get) # contar la edad que mas se repite

print(f"""La edad que más se repite es : {edades_repetidad}
La edad que menos se repite : {edad_menos_repetidad} 
frecuencias en la que se repite cada edad:        """)

for edad,frecuencia in frecuencia_edades.items():
    print(f"""edad {edad} : {frecuencia} veces.""")



