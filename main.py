import random


def demander_nombre(message, maximum):
    """Redemande un nombre tant que la saisie n'est pas valide."""
    while True:
        try:
            nombre = int(input(message))
        except ValueError:
            print("Erreur : tape un nombre entier.")
            continue
        if 1 <= nombre <= maximum:
            return nombre
        print("Erreur : le nombre doit être entre 1 et", maximum)



nombre_mystere = random.randint(1, 100)
essais = 1

print("Bienvenue dans le jeu du nombre mystère !")
proposition = demander_nombre("Devine le nombre entre 1 et 100 : ", 100)

while proposition != nombre_mystere:
    if proposition < nombre_mystere:
        print("C'est plus grand !")
    else:
        print("C'est plus petit !")
    proposition = demander_nombre("Essaie encore : ", 100)
    essais = essais + 1

print("Bravo, tu as trouvé ! Nombre d'essais :", essais)