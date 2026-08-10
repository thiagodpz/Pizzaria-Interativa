from dataclasses import dataclass

@dataclass
class Produto:
    id: int | None
    nome: str
    preco: float
    estoque: int
    categoria: str
