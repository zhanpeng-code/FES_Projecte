class Connection:
    """Representa una conexion dirigida entre dos nodos."""

    def __init__(self, start_node, end_node, weight):
        self.start_node = start_node
        self.end_node = end_node
        self.weight = float(weight)

    def __str__(self):
        return (
            f"{self.start_node.node_id} --({self.weight:g})--> "
            f"{self.end_node.node_id}"
        )

    def to_dict(self):
        return {
            "start": self.start_node.node_id,
            "end": self.end_node.node_id,
            "weight": self.weight,
        }
