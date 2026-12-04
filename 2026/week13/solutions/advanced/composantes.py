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

if __name__ == '__main__':
    # graphe obtenu à la question 1
    graphe = {'A': ['B'], 'B': ['A'], 'C': ['D'], 'D': ['C'],
              'E': ['F', 'G'], 'F': ['E'], 'G': ['E']}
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
