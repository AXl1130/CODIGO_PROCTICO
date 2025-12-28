import random
ganador=54
numero_ganador = random.randint(1,100)

    
print("bienvidos al programa al juego")


while True:
    print("este tiene dos versiones ")
    print("1.numero estatico del 1 al 10")
    print("2.numero aleatorio del 1 al 10")
    opcion = int(input("elige una opcion.."))

    if opcion == 1 :
        while True:
            numero_jugador = int(input("ingresa un numero del 1 al 10 para ver tu suerte... "))

            if numero_jugador  == ganador:
                print(f"""Ganaste con el número {g}

            """)
                break
            else :
                print("no haz ganador sigue intentando..")
            


    elif opcion == 2:
        while True:
            numero_jugador = int(input("ingresa un numero del 1 al 10 para ver tu suerte... "))

            if numero_jugador  == numero_ganador:
                print(f"""Ganaste con el número {numero_ganador}

            """)
                break
            else :
                print("no haz ganador sigue intentando..")
    else : print("opcion no valida..")







