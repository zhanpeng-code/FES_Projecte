class Node:
    def __init__(self, node_id, x=0, y=0):
        self.node_id = node_id
        self.x = x
        self.y = y
    def __str__(self):
        return f"Node({self.node_id})"