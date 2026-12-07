import random

# La fonction piece(l) retourne une liste de longueur l contenant des 0 et des 1, considérez un 1 comme un succès, i.e. une fois où la pièce tombe sur pile, et 0 comme un échec.

def piece(l):
    return [random.randint(0, 1) for i in range(l)]


def proba(n, l, iter=10000):
    # n correspond au nombre de succès et l au nombre d'essais. Iter correspond au nombre d'expériences que vous allez
    # réaliser pour obtenir la réponse. Il devrait être grand mais pas trop (sinon le programme prendra trop de
    # temps à s'exécuter). 10000 est un bon nombre d'itérations.
    occurences = 0
    for i in range(iter):
        flips = piece(l)  # On simule une expérience de l lancers.
        count = sum(flips)  # On compte le nombre de fois que l'on obtient pile
        if count == n:  # Si le nombre de piles obtenu correspond à la probabilité que l'on veut estimer
            occurences += 1  # On ajoute 1 à notre estimateur de probabilité
    return occurences / iter  # Divise notre estimateur de probabilité par le nombre total d'expériences réalisées.


n = 5
l = 10
print("La probabilité d'avoir {} piles en {} lancers de pièce est approximativement égale à {}".format(n, l, proba(n, l,10000)))
