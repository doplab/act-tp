import math

def distance(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)

def relier_composantes(postes, racine):
    # complétez ici
    pass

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
