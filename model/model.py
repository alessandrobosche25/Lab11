import networkx as nx
from collections import deque
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = DAO.get_stazioni()
        self._id_map = {stazione.id: stazione for stazione in self._stazioni}

    def build_graph(self, year: int):
        self.G.clear()
        tratte = DAO.get_tratte_fino_anno(year)
        for id_stazione1, id_stazione2 in tratte:
            self.G.add_edge(self._id_map[id_stazione1], self._id_map[id_stazione2])

    def get_nodes(self):
        return sorted(self.G.nodes(), key=lambda stazione: stazione.nome)

    def get_num_neighbors(self, node):
        return self.G.degree(node)

    def get_num_connected_components(self):
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        print(f"BFS tree: {len(a)} | Iterativo: {len(b)} | Ricorsivo: {len(c)} | Uguali: {set(a) == set(b) == set(c)}")

        return sorted(a, key=lambda stazione: stazione.nome)

    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)
        return [nodo for nodo in albero.nodes() if nodo != start]

    def get_reachable_iterative(self, start):
        visitati = {start}
        da_visitare = deque([start])
        while da_visitare:
            nodo = da_visitare.popleft()
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
        visitati.remove(start)
        return list(visitati)

    def get_reachable_recursive(self, start):
        visitati = set()
        self._dfs_ricorsiva(start, visitati)
        visitati.remove(start)
        return list(visitati)

    def _dfs_ricorsiva(self, nodo, visitati):
        visitati.add(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._dfs_ricorsiva(vicino, visitati)