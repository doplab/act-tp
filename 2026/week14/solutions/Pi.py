import random

def inside(point):  # Point définit sous la forme d'un tuple
    # Cette fonction permet de vérifier si un point se trouve à l'intérieur ou sur le cercle
    return (point[0] ** 2 + point[1] ** 2) <= 1

def estimate_pi():
    count = 0  # On initialise le nombre de points dans le cercle
    iter = 10000  # Plus cette valeur augmente, plus on se rapproche de la valeur de pi
    for i in range(iter):
        x = random.random()  # Génère la première coordonnée
        y = random.random()  # Génère la deuxième coordonnée
        point = (x, y)  # Crée le point

        # inside retourne True (compté comme 1) si le point est dans le quart de disque,
        # bord compris, et False (compté comme 0) sinon.
        count += inside(point)

    return (count / iter) * 4  # Retourne selon la formule donnée dans l'exercice.


print("L'approximation du chiffre pi est : {}".format(estimate_pi()))