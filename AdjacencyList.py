class AdjacencyList:
    def __init__(self):
        self.nodes = {}  # id -> parent_id

    def add_node(self, node_id: int, parent_id: int | None):
        self.nodes[node_id] = parent_id

    def __repr__(self):
        return f"AdjacencyList({self.nodes})"