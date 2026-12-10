class TreapNode:
    # TODO: créez un constructeur avec key, priority, left et right dans l'objet (self)

    def __str__(self):
        def display(node, prefix="", branch=""):
            if node is None:
                return ""

            result = f"{prefix}{branch}({node.key}, {node.priority})\n"

            children = []
            if node.left is not None:
                children.append(("L", node.left))
            if node.right is not None:
                children.append(("R", node.right))

            for i, (side, child) in enumerate(children):
                last = (i == len(children) - 1)
                connector = "└── " if last else "├── "

                result += display(
                    child,
                    prefix + ("    " if branch.startswith("└") else
                            "│   " if branch.startswith("├") else ""),
                    connector + side + ": "
                )

            return result

        return display(self).rstrip()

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
