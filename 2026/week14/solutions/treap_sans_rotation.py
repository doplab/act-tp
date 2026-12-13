class TreapNode:
    def __init__(self, key, priority, left = None, right = None):
        self.left = left
        self.right = right
        self.key = key
        self.priority = priority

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
    if len(points) == 0:
        return None

    sorted_points = sorted(points, key = lambda x : x[1]) # trier selon le priority (en 2ème position)
    key, priority = sorted_points[len(sorted_points) - 1] # point avec max priority
    sorted_points.pop() # supprime le point avec le maximum priority

    tn = TreapNode(key, priority) # crée le noeud

    points_right = [pt for pt in sorted_points if pt[0] > key] # on peut aussi utiliser une boucle-for
    points_left =  [pt for pt in sorted_points if pt[0] < key]

    tn.left = create_treap_from_points(points_left)
    tn.right = create_treap_from_points(points_right)
    return tn

if __name__ == '__main__':
    points = [(1, 66), (2, 1), (4, 94), (5, 26), (8, 20), (9, 4), (10, 30)]
    print(create_treap_from_points(points))
