from src.repositories.produto_repository import ProdutoRepository
from src.services.pedido_service import PedidoService

class LojaController:
    def __init__(self):
        self.repo = ProdutoRepository()
        self.service = PedidoService()

    def exibir_pizzas(self):
        return self.repo.listar_por_categoria('pizza')

    def exibir_adicionais(self):
        return self.repo.listar_por_categoria('adicional')

    def criar_pedido(self, cliente: str, endereco: str = ''):
        return self.service.criar_pedido(cliente, endereco)

    def adicionar_item(self, pedido, produto_id: int, quantidade: int):
        return self.service.adicionar_item(pedido, produto_id, quantidade)

    def remover_item(self, pedido, indice: int):
        return self.service.remover_item(pedido, indice)

    def aplicar_desconto_fidelidade(self, pedido):
        return self.service.aplicar_desconto(pedido)

    def fechar_pedido(self, pedido, forma_pagamento: str, parcelas: int = 1):
        return self.service.fechar_pedido(pedido, forma_pagamento, parcelas)
