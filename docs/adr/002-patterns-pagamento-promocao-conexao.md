# ADR-002 — Strategy, Decorator e Singleton

- **Status:** Aceita
- **Data:** 10/08/2026

## Contexto

O sistema precisa tratar diferentes formas de pagamento, aplicar uma promoção sem alterar diretamente a classe `Pedido` e compartilhar uma única conexão SQLite entre os repositories. Essas necessidades representam pontos de variação diferentes e justificam o uso de padrões de projeto.

## Decisão

Implementar **exatamente três Design Patterns**:

1. **Strategy** — `src/strategies/pagamento.py`
   - cada forma de pagamento implementa o mesmo contrato de cálculo;
   - PIX aplica 3% de desconto;
   - cartão mantém o valor até 2 parcelas e aplica 3% de acréscimo acima disso;
   - boleto mantém o valor.

2. **Decorator** — `src/decorators/pedido_decorators.py`
   - `PedidoDecorator` envolve um pedido e delega suas operações;
   - `DescontoFidelidadeDecorator` acrescenta dinamicamente 5% de desconto quando existem duas ou mais pizzas;
   - a classe `Pedido` permanece sem conhecer a promoção.

3. **Singleton** — `src/repositories/conexao_bd.py`
   - `ConexaoBD` mantém apenas uma instância de conexão SQLite durante a execução.

## Consequências

### Positivas

- novas estratégias de pagamento podem ser acrescentadas isoladamente;
- promoções podem ser aplicadas sem modificar o Model principal;
- repositories compartilham a mesma conexão;
- as responsabilidades dos padrões ficam fáceis de localizar e demonstrar.

### Negativas / trade-offs

- Strategy e Decorator aumentam o número de classes em relação a uma solução com condicionais simples;
- o Singleton cria estado compartilhado e precisa ser controlado em testes;
- a implementação atual possui apenas uma promoção, então o benefício do Decorator cresce principalmente quando novas promoções forem adicionadas.
