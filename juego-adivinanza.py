
from operator import truediv
import random

numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False


"""
# Variante 1

print("Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cant_intentos < cant_max_intentos:
    numero = int(input("Introduce un numero del 1 al 99: "))      

    if numero == numero_secreto:
        print ("Felicitaciones has adivinado el numero secreto!!!")
        adivinado = True
    elif numero < numero_secreto:
        print ("El numero secreto es mayor al ingresado!!!")
    else: 
        print ("El numero secreto es menor al ingresado!!!")
    
    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
    print ("GAME OVER - No has podido adivinar dentro de la cantidad máxima de intentos !!!")

"""


# Variante 2

print("Bienvenido al juego de adivinar el número secreto!")

while not adivinado:

    if not cant_intentos < cant_max_intentos:
        print ("GAME OVER - No has podido adivinar dentro de la cantidad máxima de intentos !!!")
        break

    numero = int(input("Introduce un numero del 1 al 99: "))      # CASTEO - transforma el string del input en INT

    if numero == numero_secreto:
        print ("Felicitaciones has adivinado el numero secreto!!!")
        adivinado = True
    elif numero < numero_secreto:
        print ("El numero secreto es mayor al ingresado!!!")
    else: 
        print ("El numero secreto es menor al ingresado!!!")
    
    cant_intentos += 1




