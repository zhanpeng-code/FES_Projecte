class Connection:

    def __init__(self, s, e, w):
        self.start_node = s
        self.end_node = e
        self.weight = w

    def __str__(self):
        return f"{self.start_node.node_id} --({self.weight})-- {self.end_node.node_id}"