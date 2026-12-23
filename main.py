import random

nombre_mystere = random.randint(1, 100)

print("Bienvenue dans le jeu du nombre mystère !")
proposition = int(input("Devine le nombre entre 1 et 100 : "))

while proposition != nombre_mystere:
    if proposition < nombre_mystere:
        print("C'est plus grand !")
    else:
        print("C'est plus petit !")
    proposition = int(input("Essaie encore : "))

print("Bravo, tu as trouvé !")