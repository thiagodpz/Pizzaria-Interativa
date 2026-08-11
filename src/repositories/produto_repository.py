from .conexao_bd import ConexaoBD
from src.models.produto import Produto

class ProdutoRepository:
    def __init__(self):
        self.db = ConexaoBD().conexao
        self.db.execute('''CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL,
            categoria TEXT NOT NULL
        )''')
        self.db.commit()

    def salvar(self, produto: Produto):
        cur = self.db.execute(
            'INSERT INTO produtos(nome, preco, estoque, categoria) VALUES (?, ?, ?, ?)',
            (produto.nome, produto.preco, produto.estoque, produto.categoria)
        )
        self.db.commit()
        produto.id = cur.lastrowid
        return produto

    def listar_todos(self):
        rows = self.db.execute('SELECT * FROM produtos ORDER BY categoria DESC, id').fetchall()
        return [Produto(r['id'], r['nome'], r['preco'], r['estoque'], r['categoria']) for r in rows]

    def listar_por_categoria(self, categoria: str):
        rows = self.db.execute('SELECT * FROM produtos WHERE categoria=? ORDER BY id', (categoria,)).fetchall()
        return [Produto(r['id'], r['nome'], r['preco'], r['estoque'], r['categoria']) for r in rows]

    def buscar_por_id(self, produto_id: int):
        r = self.db.execute('SELECT * FROM produtos WHERE id=?', (produto_id,)).fetchone()
        return Produto(r['id'], r['nome'], r['preco'], r['estoque'], r['categoria']) if r else None

    def atualizar_estoque(self, produto_id: int, novo_estoque: int):
        self.db.execute('UPDATE produtos SET estoque=? WHERE id=?', (novo_estoque, produto_id))
        self.db.commit()
