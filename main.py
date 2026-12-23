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


print("Bienvenue dans le jeu du nombre mystère !")
print("1 = facile (1 à 50)")
print("2 = moyen (1 à 100)")
print("3 = difficile (1 à 500)")
niveau = demander_nombre("Choisis ton niveau : ", 3)

if niveau == 1:
    maximum = 50
elif niveau == 2:
    maximum = 100
else:
    maximum = 500

nombre_mystere = random.randint(1, maximum)
essais = 1
print("Devine le nombre entre 1 et", maximum)
proposition = demander_nombre("Ta proposition : ", maximum)

while proposition != nombre_mystere:
    if proposition < nombre_mystere:
        print("C'est plus grand !")
    else:
        print("C'est plus petit !")
    proposition = demander_nombre("Essaie encore : ", maximum)
    essais = essais + 1

print("Bravo, tu as trouvé ! Nombre d'essais :", essais)