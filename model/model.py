import networkx as nx
from database.dao import DAO
from model.magazzino import Magazzino

fattore_strada = {
    'autostrada': 1.0,
    'statale': 1.5,
    'sterrata': 2
}

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""

        self.G = nx.Graph()
        self.magazzini = None
        self.connessioni = None

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.magazzini = DAO.get_magazzini(year)
        self.connessioni = DAO.get_connessioni(self.magazzini, year)

        self.G.clear()

        self.G.add_nodes_from(self.magazzini.values())

        for c in self.connessioni.values():
            m1, m2 = c.m1, c.m2
            peso = self._calcola_peso(c)
            if peso is not None:
                self.G.add_edge(m1, m2, weight=peso)

    def _calcola_peso(self, c):

        try:
            distanza = float(getattr(c, 'distanza'))
        except Exception:
            return None

        tipo_strada = getattr(c, 'tipo_strada')
        if tipo_strada not in fattore_strada:
            return None

        fattore = fattore_strada[tipo_strada]
        return distanza * fattore

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        peso = [d['weight'] for _, _, d in self.G.edges(data=True)]
        if not peso:
            return None, None

        return min(peso), max(peso)

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = sum(1 for _, _, d in self.G.edges(data=True) if d['weight'] < soglia)
        maggiori = sum(1 for _, _, d in self.G.edges(data=True) if d['weight'] > soglia)
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
