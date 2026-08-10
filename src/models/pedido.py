from dataclasses import dataclass, field
from .produto import Produto


@dataclass
class ItemPedido:
    produto: Produto
    quantidade: int

    @property
    def subtotal(self) -> float:
        return self.produto.preco * self.quantidade


@dataclass
class Pedido:
    cliente: str
    endereco: str
    itens: list[ItemPedido] = field(default_factory=list)

    @property
    def subtotal(self) -> float:
        return sum(item.subtotal for item in self.itens)

    @property
    def desconto(self) -> float:
        return 0.0

    @property
    def total(self) -> float:
        return self.subtotal

    def quantidade_pizzas(self) -> int:
        return sum(
            item.quantidade
            for item in self.itens
            if item.produto.categoria == "pizza"
        )
