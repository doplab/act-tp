def bfs(graph, start):
    # complétez ici (parcours en largeur de la série 12)
    pass

def trouver_racines(graphe):
    # complétez ici
    pass

def nombre_composantes(racine):
    # complétez ici
    pass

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
