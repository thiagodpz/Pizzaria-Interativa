from src.models.pedido import Pedido, ItemPedido
from src.repositories.produto_repository import ProdutoRepository
from src.decorators.pedido_decorators import DescontoFidelidadeDecorator
from src.strategies.pagamento import PagamentoFactory


class PedidoService:
    """Concentra as regras de negocio relacionadas a montagem do pedido."""

    def __init__(self):
        self.repo = ProdutoRepository()

    def criar_pedido(self, cliente: str, endereco: str = "") -> Pedido:
        return Pedido(cliente=cliente, endereco=endereco)

    def adicionar_item(self, pedido: Pedido, produto_id: int, quantidade: int) -> None:
        produto = self.repo.buscar_por_id(produto_id)
        if not produto:
            raise ValueError("Produto não encontrado.")
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        ja_no_carrinho = sum(
            item.quantidade
            for item in pedido.itens
            if item.produto.id == produto_id
        )
        if ja_no_carrinho + quantidade > produto.estoque:
            raise ValueError(f"Estoque insuficiente. Disponível: {produto.estoque}.")

        for item in pedido.itens:
            if item.produto.id == produto_id:
                item.quantidade += quantidade
                return

        pedido.itens.append(ItemPedido(produto=produto, quantidade=quantidade))

    def remover_item(self, pedido: Pedido, indice: int) -> None:
        if 0 <= indice < len(pedido.itens):
            pedido.itens.pop(indice)

    def aplicar_desconto(self, pedido: Pedido):
        """Envolve o pedido em um Decorator sem alterar a classe Pedido."""
        decorado = DescontoFidelidadeDecorator(pedido)
        return decorado, decorado.elegivel

    def fechar_pedido(self, pedido: Pedido, forma_pagamento: str, parcelas: int = 1) -> float:
        if not pedido.itens:
            raise ValueError("O pedido está vazio.")
        if not pedido.endereco.strip():
            raise ValueError("Informe o endereço de entrega.")
        if pedido.quantidade_pizzas() == 0:
            raise ValueError("Adicione pelo menos uma pizza.")

        pedido_final, _ = self.aplicar_desconto(pedido)
        estrategia = PagamentoFactory.criar(forma_pagamento)
        valor_final = estrategia.calcular(pedido_final.total, parcelas)

        # Revalidação do estoque imediatamente antes da confirmação.
        for item in pedido.itens:
            produto_atual = self.repo.buscar_por_id(item.produto.id)
            if produto_atual is None or produto_atual.estoque < item.quantidade:
                disponivel = 0 if produto_atual is None else produto_atual.estoque
                raise ValueError(
                    f"Estoque de {item.produto.nome} mudou. Disponível: {disponivel}."
                )

        # Atualiza o estoque somente depois de todas as validações passarem.
        for item in pedido.itens:
            produto_atual = self.repo.buscar_por_id(item.produto.id)
            self.repo.atualizar_estoque(
                item.produto.id,
                produto_atual.estoque - item.quantidade,
            )

        return valor_final
