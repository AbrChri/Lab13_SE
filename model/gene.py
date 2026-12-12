from dataclasses import dataclass

@dataclass
class Gene:
    id_gene : str
    localizzazione : str

    def __str__(self):
        return f"{self.id_gene} ({self.localizzazione})"

    def __hash__(self):
        return hash(self.id_gene)
