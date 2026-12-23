import random

nombre_mystere = random.randint(1, 100)

print("Bienvenue dans le jeu du nombre mystère !")
proposition = int(input("Devine le nombre entre 1 et 100 : "))

if proposition == nombre_mystere:
    print("Bravo, tu as trouvé !")
else:
    print("Perdu, le nombre était", nombre_mystere)