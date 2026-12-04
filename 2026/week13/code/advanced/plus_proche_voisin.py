import math

def distance(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)

def plus_proche_voisin(nom, postes):
    # complétez ici
    pass

def graphe_plus_proche_voisin(postes):
    # complétez ici
    pass

if __name__ == '__main__':
    postes = {'A': (0, 0), 'B': (0, 1), 'C': (4, 4), 'D': (6, 4),
              'E': (9, 1), 'F': (11, 0), 'G': (10, 4)}
    print(plus_proche_voisin('G', postes))
    # Résultat attendu : E
    print(graphe_plus_proche_voisin(postes))
    # Résultat attendu :
    # {'A': ['B'], 'B': ['A'], 'C': ['D'], 'D': ['C'], 'E': ['F', 'G'], 'F': ['E'], 'G': ['E']}
