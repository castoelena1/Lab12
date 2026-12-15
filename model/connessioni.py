from dataclasses import dataclass
from model.magazzino import Magazzino
import datetime

@dataclass
class Connessione:
    m1: Magazzino
    m2: Magazzino
    distanza: float = 0.0
    tipo_strada: str = "autostrada"
    durata: str = "00:00:00"

    def __str__(self):
        return  (f"Connessione: {self.m1.nome} - {self.m2.nome}, "
                 f"distanza: {self.distanza} km, tipo: {self.tipo_strada}, "
                 f"durata: {self.durata}")

    def __repr__(self):
        return self.__str__()