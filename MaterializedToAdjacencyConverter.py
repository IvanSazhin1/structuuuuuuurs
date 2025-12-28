import MaterializedPath
import AdjacencyList
class MaterializedToAdjacencyConverter:
    @staticmethod
    def convert(mp: MaterializedPath) -> AdjacencyList:
        adj = AdjacencyList()

        for node_id, path in mp.paths.items():
            parts = path.strip("/").split("/")
            if len(parts) == 1:
                adj.add_node(node_id, None)
            else:
                parent_id = int(parts[-2])
                adj.add_node(node_id, parent_id)

        return adj