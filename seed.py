from src.repositories.produto_repository import ProdutoRepository
from src.models.produto import Produto

PRODUTOS = [
    Produto(None, 'Pizza Marguerita', 39.90, 30, 'pizza'),
    Produto(None, 'Pizza Calabresa', 42.90, 30, 'pizza'),
    Produto(None, 'Pizza Portuguesa', 44.90, 25, 'pizza'),
    Produto(None, 'Pizza Frango com Catupiry', 45.90, 25, 'pizza'),
    Produto(None, 'Pizza Quatro Queijos', 47.90, 20, 'pizza'),
    Produto(None, 'Pizza Pepperoni', 46.90, 20, 'pizza'),
    Produto(None, 'Pizza Chocolate com Morango', 41.90, 15, 'pizza'),
    Produto(None, 'Refrigerante 2L', 12.90, 40, 'adicional'),
    Produto(None, 'Suco Natural 500ml', 9.90, 30, 'adicional'),
    Produto(None, 'Água Mineral 500ml', 4.90, 50, 'adicional'),
    Produto(None, 'Borda Recheada Catupiry', 8.90, 30, 'adicional'),
    Produto(None, 'Porção de Pão de Alho', 14.90, 20, 'adicional'),
]

def popular():
    repo = ProdutoRepository()
    if repo.listar_todos():
        print('Banco já populado.')
        return
    for produto in PRODUTOS:
        repo.salvar(produto)
    print(f'{len(PRODUTOS)} produtos inseridos.')

if __name__ == '__main__':
    popular()
