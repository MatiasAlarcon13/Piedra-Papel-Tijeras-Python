jugador_1 = input("Ingrese su nombre, jugador 1: ").strip().upper()
jugador_2 = input("Ingrese su nombre, jugador 2: ").strip().upper()

print(f"\nJugador 1: {jugador_1}.\n"
      f"Jugador 2: {jugador_2}.\n")

salida = False
while salida == False:
    opcion_jugador_1 = input(f"{jugador_1} Ingrese piedra, papel o tijeras: ").strip().lower()
    opcion_jugador_2 = input(f"{jugador_2} Ingrese piedra, papel o tijeras: ").strip().lower()

    if (opcion_jugador_1 == "piedra" or opcion_jugador_1 == "papel" or opcion_jugador_1 == "tijeras") and (opcion_jugador_2 == "piedra" or opcion_jugador_2 == "papel" or opcion_jugador_2 == opcion_jugador_2 == "tijeras"):
        
        condicion_1 = opcion_jugador_1 == "piedra" and opcion_jugador_2 == "tijeras"
        condicion_2 = opcion_jugador_1 == "papel" and opcion_jugador_2 == "piedra"
        condicion_3 = opcion_jugador_1 == "tijeras" and opcion_jugador_2 == "papel"

        if opcion_jugador_1 == opcion_jugador_2:
            print(f"\nEMPATE: {jugador_1} y {jugador_2} EMPATARON\n")
        elif condicion_1 or condicion_2 or condicion_3:
            print(f"\n¡FELICIDADES {jugador_1} HAZ GANADO!\n")
        else:
            print(f"\n¡FELICIDADES {jugador_2} HAZ GANADO!\n")

        salir = "."
        while salir != "si" and salir != "no":
            salir = input("¿Desea finalizar el juego?: ").strip().lower()
            if salir == "si":
                salida = True
                print("\nFINALIZANDO JUEGO...\n")
            if salir != "si" and salir != "no":
                print("\n¡INGRESO INVALIDO!\n")
    else:
        print("\n¡INGRESO INVALIDO!\n")