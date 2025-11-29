import random

characters = "A7f$kP2@Q"  

length = int(input("Introduce la longitud de la contraseña: "))

password = ""

for _ in range(length):
    password += random.choice(characters)

print("Tu contraseña generada es:", password)