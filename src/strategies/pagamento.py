from abc import ABC, abstractmethod

class PagamentoStrategy(ABC):
    @abstractmethod
    def calcular(self, valor: float, parcelas: int = 1) -> float:
        ...

class PixStrategy(PagamentoStrategy):
    def calcular(self, valor: float, parcelas: int = 1) -> float:
        return valor * 0.97

class CartaoStrategy(PagamentoStrategy):
    def calcular(self, valor: float, parcelas: int = 1) -> float:
        return valor if parcelas <= 2 else valor * 1.03

class BoletoStrategy(PagamentoStrategy):
    def calcular(self, valor: float, parcelas: int = 1) -> float:
        return valor

class PagamentoFactory:
    @staticmethod
    def criar(forma: str) -> PagamentoStrategy:
        mapa = {'pix': PixStrategy(), 'cartao': CartaoStrategy(), 'boleto': BoletoStrategy()}
        return mapa[forma]
