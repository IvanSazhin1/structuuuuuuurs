class MaterializedPath:
    def __init__(self):
        self.paths = {}  # id -> path

    def add_node(self, node_id: int, path: str):
        self.paths[node_id] = path

    def __repr__(self):
        return f"MaterializedPath({self.paths})"