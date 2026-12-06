import math

def distance(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)

# Question 1
def cable_le_moins_cher(paires, postes):
    # complétez ici
    pass

def plus_proche_voisin(nom, postes):
    # complétez ici (utilisez cable_le_moins_cher)
    pass

def graphe_plus_proche_voisin(postes):
    # complétez ici
    pass

# Question 2
def bfs(graph, start):
    # complétez ici (parcours en largeur de la série 12)
    pass

def trouver_racines(graphe):
    # complétez ici
    pass

def nombre_composantes(racine):
    # complétez ici
    pass

# Question 3
def relier_composantes(postes, racine):
    # complétez ici (utilisez nombre_composantes et cable_le_moins_cher)
    pass

def cout_total(graphe, cables, postes):
    # complétez ici
    pass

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
