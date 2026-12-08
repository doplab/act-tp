class TreapNode:
    def __init__(self, key, priority, left = None, right = None):
        # TODO: enregistrer key, priority, left et right dans l'objet (self)
        pass

    def __str__(self):
        # TODO: retourner une chaîne de caractères qui décrit le noeud et ses deux sous-arbres
        pass

def create_treap_from_points(points):
    # TODO: cas de base, la liste est vide

    # TODO: trier les points selon leur priorité, puis retirer le point de priorité maximale

    # TODO: créer le noeud racine

    # TODO: séparer les points restants en deux listes (clés plus petites / plus grandes)

    # TODO: construire récursivement les sous-arbres gauche et droit
    pass

if __name__ == '__main__':
    points = [(1, 66), (2, 1), (4, 94), (5, 26), (8, 20), (9, 4), (10, 30)]
    print(create_treap_from_points(points))
