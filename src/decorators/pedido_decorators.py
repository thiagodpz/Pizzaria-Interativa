"""Implementacao do padrao Decorator para promocoes do pedido.

O objeto decorador envolve um Pedido (ou outro decorador) e acrescenta uma
responsabilidade sem modificar a classe Pedido: calcular o desconto de
fidelidade quando houver duas ou mais pizzas.
"""


class PedidoDecorator:
    """Decorator base: delega atributos e comportamentos ao pedido envolvido."""

    def __init__(self, pedido):
        self._pedido = pedido

    def __getattr__(self, nome):
        return getattr(self._pedido, nome)

    @property
    def subtotal(self) -> float:
        return self._pedido.subtotal

    @property
    def desconto(self) -> float:
        return self._pedido.desconto

    @property
    def total(self) -> float:
        return self._pedido.total


class DescontoFidelidadeDecorator(PedidoDecorator):
    """Adiciona 5% de desconto quando o pedido possui 2+ pizzas."""

    PERCENTUAL = 0.05

    @property
    def desconto(self) -> float:
        desconto_anterior = self._pedido.desconto
        if self.quantidade_pizzas() >= 2:
            return desconto_anterior + self.subtotal * self.PERCENTUAL
        return desconto_anterior

    @property
    def total(self) -> float:
        return self.subtotal - self.desconto

    @property
    def elegivel(self) -> bool:
        return self.quantidade_pizzas() >= 2
