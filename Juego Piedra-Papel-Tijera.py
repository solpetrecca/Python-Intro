nombre1 = input("Jugador 1, ingresa tu nombre: ")
nombre2 = input("Jugador 2, ingresa tu nombre: ")

jugador1 = input("Jugador 1, Qué eliges? Piedra, papel o tijeras?: ")
jugador2 = input("Jugador 2, Qué eliges? Piedra, papel o tijeras?: ")

if jugador1 == "tijera" : jugador1 = "tijeras"
if jugador2 == "tijera" : jugador2 = "tijeras"

if jugador1 == jugador2:
    print("Empate!")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
    print(f"{nombre1} gana!")
else: 
    print(f"{nombre2} gana!")