# places cette méthode à l'intérieur de TreapNode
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
