import random

def generer_graphe(n, poids_max=100):
    """Retourne la liste des arêtes (i, j, w) d'un graphe complet à n sommets.
    Chaque arête relie les sommets i et j (avec i < j) et a un poids entier w
    choisi au hasard entre 1 et poids_max."""
    aretes = []
    for i in range(n):
        for j in range(i + 1, n):
            aretes.append((i, j, random.randint(1, poids_max)))
    return aretes

def poids_moyen_exact(aretes):
    somme = 0
    for (i, j, w) in aretes:
        somme += w
    return somme / len(aretes)

def poids_moyen_monte_carlo(aretes, k):
    somme = 0
    for _ in range(k):
        indice = random.randint(0, len(aretes) - 1) # une arête au hasard
        i, j, w = aretes[indice]
        somme += w
    return somme / k

if __name__ == '__main__':
    aretes = generer_graphe(1000)
    print(f"Nombre d'arêtes : {len(aretes)}")
    print(f"Poids moyen exact : {poids_moyen_exact(aretes)}")
    for k in [10, 100, 1000, 10000]:
        print(f"k = {k} : estimation = {poids_moyen_monte_carlo(aretes, k)}")
