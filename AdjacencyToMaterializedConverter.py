import MaterializedPath
import AdjacencyList
class AdjacencyToMaterializedConverter:
    @staticmethod
    def convert(adj: AdjacencyList) -> MaterializedPath:
        mp = MaterializedPath()

        # находим корень
        roots = [nid for nid, pid in adj.nodes.items() if pid is None]
        if len(roots) != 1:
            raise ValueError("Должен быть ровно один корень")

        root = roots[0]
        AdjacencyToMaterializedConverter._build_paths(
            adj, mp, root, f"/{root}")
        return mp

    @staticmethod
    def _build_paths(adj, mp, current, path):
        mp.add_node(current, path)

        for node, parent in adj.nodes.items():
            if parent == current:
                AdjacencyToMaterializedConverter._build_paths(
                    adj, mp, node, f"{path}/{node}")