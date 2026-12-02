

import random

numero_secreto = random.randint(1,101)
cantidad_intentos = 0
cant_max_intentos = 10
adivinado = False

print("Bienvenido al juego de adivinar el numero secreto")

while not adivinado and cantidad_intentos < cant_max_intentos:
    entrada = input("Introduce un numero del 1 al 100: ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones, adivinaste!")
        adivinado = True
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")
    cantidad_intentos += 1

if not cantidad_intentos < cant_max_intentos:
    print(f"Perdiste, el numero secreto era {numero_secreto}.")