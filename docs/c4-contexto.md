# C4 Model — Nível 1: Contexto

O diagrama de contexto mostra o sistema como uma única unidade e seus principais relacionamentos externos.

```mermaid
flowchart LR
    C["Pessoa: Cliente\nMonta e finaliza pedidos"]
    S["Sistema: Pizzaria Interativa\nMVP desktop em Python"]
    DB[("Sistema externo: SQLite\nCatálogo e estoque")]

    C -->|Seleciona itens, entrega e pagamento| S
    S -->|Consulta produtos e atualiza estoque| DB
```

## Elementos

- **Cliente:** usuário que escolhe pizzas e adicionais, informa endereço e forma de pagamento.
- **Pizzaria Interativa:** sistema responsável por montar o pedido, validar estoque, aplicar desconto e calcular o valor final.
- **SQLite:** persistência local utilizada para armazenar catálogo e estoque.

A versão PlantUML/C4-PlantUML está em `docs/diagramas/c4-contexto.puml`.
