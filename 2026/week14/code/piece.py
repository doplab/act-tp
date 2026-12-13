import random

# la fonction piece renvoie une liste contenant des 0 et des 1, considérez un 1 comme un succès, i.e. une fois ou la pièce tombe sur pile, et 0 comme un échec

def piece(l):
    return [random.randint(0, 1) for i in range(l)]

def proba(n,l,iter=10000):
    # votre programme ici
    
    return None