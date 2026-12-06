import math

def distance(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)

# Question 1
def cable_le_moins_cher(paires, postes):
    meilleur = None
    meilleure_distance = math.inf # aucune distance n'est plus grande que math.inf
    for u, v in paires:
        d = distance(postes[u], postes[v])
        if d < meilleure_distance:
            meilleure_distance = d
            meilleur = (u, v, d)
    return meilleur

def plus_proche_voisin(nom, postes):
    paires = []
    for autre in postes: # on parcourt les noms des postes
        if autre != nom: # un poste n'est pas son propre voisin
            paires.append((nom, autre))
    u, v, w = cable_le_moins_cher(paires, postes)
    return v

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

# Question 2
def bfs(graph, start): # parcours en largeur de la série 12
    visited = [start]
    queue = [start]
    order = []
    while len(queue) > 0:
        u = queue.pop(0)
        order.append(u)
        for v in graph[u]:
            if v not in visited:
                queue.append(v)
                visited.append(v)
    return order

def trouver_racines(graphe):
    racine = {}
    for sommet in graphe:
        if sommet not in racine: # sommet n'est atteint par aucun BFS précédent : nouvelle composante
            for v in bfs(graphe, sommet): # tous les sommets atteignables depuis sommet...
                racine[v] = sommet # ...ont sommet pour racine
    return racine

def nombre_composantes(racine):
    compteur = 0
    for sommet in racine:
        if racine[sommet] == sommet: # chaque composante a une seule racine, qui est sa propre racine
            compteur = compteur + 1
    return compteur

# Question 3
def relier_composantes(postes, racine):
    cables = []
    while nombre_composantes(racine) > 1: # tant qu'il reste plus d'une composante
        # force brute : on garde toutes les paires de postes de composantes différentes
        paires = []
        for u in postes:
            for v in postes:
                if racine[u] != racine[v]:
                    paires.append((u, v))
        u, v, w = cable_le_moins_cher(paires, postes)
        cables.append((u, v, w))
        # fusion : tous les sommets de la composante de v prennent la racine de u
        ancienne = racine[v]
        nouvelle = racine[u]
        for x in racine:
            if racine[x] == ancienne:
                racine[x] = nouvelle
    return cables

def cout_total(graphe, cables, postes):
    cout = 0
    for u in graphe:
        for v in graphe[u]: # chaque câble apparaît dans deux listes...
            cout = cout + distance(postes[u], postes[v]) / 2 # ...on compte donc la moitié à chaque fois
    for u, v, w in cables:
        cout = cout + w
    return cout

if __name__ == '__main__':
    postes = {'A': (0, 0), 'B': (0, 1), 'C': (4, 4), 'D': (6, 4),
              'E': (9, 1), 'F': (11, 0), 'G': (10, 4)}
    # Question 1
    print(plus_proche_voisin('G', postes))
    # Résultat attendu : E
    graphe = graphe_plus_proche_voisin(postes)
    print(graphe)
    # Résultat attendu :
    # {'A': ['B'], 'B': ['A'], 'C': ['D'], 'D': ['C'], 'E': ['F', 'G'], 'F': ['E'], 'G': ['E']}
    # Question 2
    print(bfs(graphe, 'E'))
    # Résultat attendu : ['E', 'F', 'G']
    racine = trouver_racines(graphe)
    print(racine)
    # Résultat attendu :
    # {'A': 'A', 'B': 'A', 'C': 'C', 'D': 'C', 'E': 'E', 'F': 'E', 'G': 'E'}
    print(nombre_composantes(racine))
    # Résultat attendu : 3
    print(racine['A'] == racine['D'])
    # Résultat attendu : False
    # Question 3
    cables = relier_composantes(postes, racine)
    print(cables)
    # Résultat attendu : [('D', 'G', 4.0), ('B', 'C', 5.0)]
    print(racine)
    # Résultat attendu :
    # {'A': 'A', 'B': 'A', 'C': 'A', 'D': 'A', 'E': 'A', 'F': 'A', 'G': 'A'}
    print(round(cout_total(graphe, cables, postes), 2))
    # Résultat attendu : 17.4
