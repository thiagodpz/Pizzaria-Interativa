# 🍕 Pizzaria Interativa — Projeto Final de Arquitetura de Software

MVP desktop desenvolvido em **Python + Tkinter + SQLite** para demonstrar aplicação prática de arquitetura e padrões de projeto.

## Funcionalidades

- listagem de pizzas e adicionais;
- seleção de quantidade e montagem do carrinho;
- validação de estoque ao adicionar e ao finalizar;
- endereço de entrega;
- desconto de fidelidade de **5% ao comprar 2 ou mais pizzas**;
- pagamento por PIX, cartão ou boleto;
- atualização do estoque após a confirmação;
- interface gráfica em Tkinter.

## Arquitetura

O projeto adota **MVC**, complementado por **Service** e **Repository** para separar responsabilidades.

```text
View (Tkinter)
      |
      v
Controller
      |
      v
Service ------> Strategy / Decorator
      |
      v
Repository
      |
      v
SQLite
```

Consulte:

- [`docs/c4-contexto.md`](docs/c4-contexto.md) — C4 Nível 1;
- [`docs/c4-container.md`](docs/c4-container.md) — C4 Nível 2;
- [`docs/adr/001-escolha-arquitetura-mvc.md`](docs/adr/001-escolha-arquitetura-mvc.md);
- [`docs/adr/002-patterns-pagamento-promocao-conexao.md`](docs/adr/002-patterns-pagamento-promocao-conexao.md);
- [`docs/defesa-projeto.md`](docs/defesa-projeto.md).

## Design Patterns

| Pattern | Implementação | Finalidade |
|---|---|---|
| **Strategy** | `src/strategies/pagamento.py` | Isolar as regras de cálculo das formas de pagamento. |
| **Decorator** | `src/decorators/pedido_decorators.py` | Acrescentar desconto de fidelidade ao pedido sem modificar a classe `Pedido`. |
| **Singleton** | `src/repositories/conexao_bd.py` | Compartilhar uma única conexão SQLite. |

## Estrutura

```text
pizzaria_interativa/
├── docs/
│   ├── adr/
│   │   ├── 001-escolha-arquitetura-mvc.md
│   │   └── 002-patterns-pagamento-promocao-conexao.md
│   ├── diagramas/
│   │   ├── c4-contexto.puml
│   │   └── c4-container.puml
│   ├── c4-contexto.md
│   ├── c4-container.md
│   └── defesa-projeto.md
├── src/
│   ├── controllers/
│   ├── decorators/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   └── strategies/
├── interface.py
├── main.py
├── seed.py
├── loja.db
└── README.md
```

## Como executar

Requer **Python 3.10+**. Tkinter e SQLite fazem parte normalmente da instalação padrão do Python.

```bash
python seed.py
python main.py
```

O `seed.py` cria/popula o catálogo apenas quando o banco ainda estiver vazio.

## Regras principais

- o pedido deve possuir pelo menos uma pizza;
- quantidades devem ser positivas e não podem superar o estoque;
- 2 ou mais pizzas ativam o Decorator de fidelidade (5%);
- PIX aplica 3% de desconto sobre o valor do pedido;
- cartão em até 2x não altera o valor; acima de 2x aplica 3% de acréscimo;
- boleto mantém o valor;
- o estoque é revalidado antes da conclusão.

## Participação do grupo

- Integrante 1 — Gustavo Sousa da Costa
- Integrante 2 — Racielle Freitas dos Santos
- Integrante 3 — Thiago Henrique Garcia da Paz

## Defesa

O arquivo [`docs/defesa-projeto.md`](docs/defesa-projeto.md) contém um roteiro/documento base para a defesa assíncrona, incluindo arquitetura, Design Patterns, trade-offs e fluxo de demonstração.
