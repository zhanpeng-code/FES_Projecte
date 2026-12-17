class Node:
    """Representa un nodo de la topologia de red."""

    def __init__(self, node_id, x=0, y=0):
        self.node_id = str(node_id)
        self.x = float(x)
        self.y = float(y)

    def __str__(self):
        return f"Node({self.node_id})"

    def to_dict(self):
        return {"id": self.node_id, "x": self.x, "y": self.y}
