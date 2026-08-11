# C4 Model — Nível 2: Container

O diagrama de containers detalha as principais partes executáveis/lógicas da aplicação e como elas se relacionam.

```mermaid
flowchart LR
    U["Cliente"]

    subgraph APP["Pizzaria Interativa"]
        V["Interface Gráfica\nTkinter"]
        C["Controller\nLojaController"]
        S["Service\nPedidoService"]
        P["Patterns\nStrategy + Decorator"]
        R["Repository\nProdutoRepository"]
        DB[("SQLite\nloja.db")]

        V --> C
        C --> S
        S --> P
        S --> R
        R --> DB
    end

    U --> V
```

## Responsabilidades

| Container | Responsabilidade |
|---|---|
| Interface Gráfica | Apresentar cardápio/carrinho e coletar dados do usuário. |
| Controller | Coordenar chamadas entre View e Service/Repository. |
| Service | Conter regras de negócio do pedido e validações. |
| Strategy / Decorator | Encapsular variações de pagamento e promoção. |
| Repository | Isolar consultas e alterações no banco. |
| SQLite | Persistir catálogo e estoque. |

A versão PlantUML/C4-PlantUML está em `docs/diagramas/c4-container.puml`.
