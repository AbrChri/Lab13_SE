from dataclasses import dataclass
from model.gene import Gene

@dataclass
class Interaction:
    g1 : Gene # Object Relational Mapping (ORM), anziché memorizzare
    g2 : Gene # l'id del gene, memorizzo direttamente l'oggetto Gene
    correlazione : float

    def __str__(self):
        return f"{self.g1} - {self.g2}: {self.correlazione:.3f}"
