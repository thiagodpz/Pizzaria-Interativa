# ADR-001 — Escolha de MVC com camadas Service e Repository

- **Status:** Aceita
- **Data:** 10/08/2026

## Contexto

O MVP precisa possuir uma interface grafica, regras de negócio para pedidos, acesso a dados SQLite e uma estrutura que deixe claras as responsabilidades de cada parte. Concentrar tudo em uma única classe aumentaria o acoplamento e tornaria a manutenção e a explicação acadêmica mais difíceis.

## Decisão

Adotar **MVC** como padrão arquitetural principal, complementado por camadas **Service** e **Repository**:

- a View é implementada pela interface Tkinter;
- `LojaController` coordena as ações solicitadas pela View;
- `PedidoService` concentra validações e regras de negócio;
- Models representam `Produto`, `Pedido` e `ItemPedido`;
- `ProdutoRepository` concentra o acesso ao SQLite.

## Consequências

### Positivas

- maior coesão: cada classe tem um objetivo mais específico;
- menor acoplamento entre interface e persistência;
- regras de negócio ficam reutilizáveis fora da interface;
- facilita testes e evolução do sistema.

### Negativas / trade-offs

- aumenta a quantidade de arquivos e classes para um MVP pequeno;
- exige disciplina para não colocar regra de negócio no Controller ou na View.
