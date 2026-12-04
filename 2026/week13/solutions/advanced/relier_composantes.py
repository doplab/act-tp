import math

def distance(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)

def relier_composantes(postes, racine):
    cables = []
    # compteur du nombre de composantes : une racine est sa propre racine
    nb_composantes = 0
    for x in racine:
        if racine[x] == x:
            nb_composantes = nb_composantes + 1
    while nb_composantes > 1: # tant qu'il reste plus d'une composante
        # force brute : on teste toutes les paires de postes
        meilleur_cable = None
        meilleure_distance = math.inf
        for u in postes:
            for v in postes:
                if racine[u] != racine[v]: # u et v sont dans deux composantes différentes
                    d = distance(postes[u], postes[v])
                    if d < meilleure_distance:
                        meilleure_distance = d
                        meilleur_cable = (u, v)
        u, v = meilleur_cable
        cables.append((u, v, meilleure_distance))
        # fusion : tous les sommets de la composante de v prennent la racine de u
        ancienne = racine[v]
        nouvelle = racine[u]
        for x in racine:
            if racine[x] == ancienne:
                racine[x] = nouvelle
        nb_composantes = nb_composantes - 1 # deux composantes n'en forment plus qu'une
    return cables

if __name__ == '__main__':
    postes = {'A': (0, 0), 'B': (0, 1), 'C': (4, 4), 'D': (6, 4),
              'E': (9, 1), 'F': (11, 0), 'G': (10, 4)}
    # racines obtenues à la question 2
    racine = {'A': 'A', 'B': 'A', 'C': 'C', 'D': 'C', 'E': 'E', 'F': 'E', 'G': 'E'}
    print(relier_composantes(postes, racine))
    # Résultat attendu : [('D', 'G', 4.0), ('B', 'C', 5.0)]
    print(racine)
    # Résultat attendu :
    # {'A': 'A', 'B': 'A', 'C': 'A', 'D': 'A', 'E': 'A', 'F': 'A', 'G': 'A'}
