import math

def distance(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)

def plus_proche_voisin(nom, postes):
    meilleur = None
    meilleure_distance = math.inf # aucune distance n'est plus grande que math.inf
    for autre in postes: # on parcourt les noms des postes
        if autre != nom: # un poste n'est pas son propre voisin
            d = distance(postes[nom], postes[autre])
            if d < meilleure_distance:
                meilleure_distance = d
                meilleur = autre
    return meilleur

def graphe_plus_proche_voisin(postes):
    graphe = {}
    for nom in postes:
        graphe[nom] = [] # au départ, aucun câble
    for nom in postes:
        voisin = plus_proche_voisin(nom, postes)
        if voisin not in graphe[nom]: # le câble existe déjà si voisin a choisi nom
            graphe[nom].append(voisin) # le câble fonctionne dans les deux sens :
            graphe[voisin].append(nom) # on l'ajoute dans les deux listes
    return graphe

if __name__ == '__main__':
    postes = {'A': (0, 0), 'B': (0, 1), 'C': (4, 4), 'D': (6, 4),
              'E': (9, 1), 'F': (11, 0), 'G': (10, 4)}
    print(plus_proche_voisin('G', postes))
    # Résultat attendu : E
    print(graphe_plus_proche_voisin(postes))
    # Résultat attendu :
    # {'A': ['B'], 'B': ['A'], 'C': ['D'], 'D': ['C'], 'E': ['F', 'G'], 'F': ['E'], 'G': ['E']}
