import sqlite3
from pathlib import Path

class ConexaoBD:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            banco = Path(__file__).resolve().parents[2] / 'loja.db'
            cls._instancia.conexao = sqlite3.connect(banco)
            cls._instancia.conexao.row_factory = sqlite3.Row
        return cls._instancia

    @classmethod
    def resetar_instancia(cls):
        if cls._instancia is not None:
            try:
                cls._instancia.conexao.close()
            except Exception:
                pass
        cls._instancia = None
