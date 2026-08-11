# Documento de Defesa — Pizzaria Interativa

## 1. Objetivo do MVP

A **Pizzaria Interativa** é um MVP desktop em Python que permite ao cliente selecionar pizzas e adicionais, definir quantidades, informar endereço de entrega, escolher a forma de pagamento e finalizar o pedido. O sistema valida o estoque, aplica automaticamente uma promoção de fidelidade e atualiza o estoque no SQLite após a confirmação.

## 2. Arquitetura escolhida

O padrão arquitetural escolhido foi **MVC**, complementado por **Service** e **Repository**. A escolha busca separar apresentação, coordenação, regras de negócio e persistência.

- **View:** `interface.py` — interface gráfica com Tkinter.
- **Controller:** `src/controllers/loja_controller.py`.
- **Model:** `src/models/`.
- **Service:** `src/services/pedido_service.py`.
- **Repository:** `src/repositories/`.

A decisão completa e seus trade-offs estão no **ADR-001**.

## 3. Design Patterns implementados

### 3.1 Strategy — formas de pagamento

Arquivo: `src/strategies/pagamento.py`.

As classes `PixStrategy`, `CartaoStrategy` e `BoletoStrategy` implementam o mesmo contrato (`PagamentoStrategy`). O `PedidoService` escolhe a estratégia apropriada sem concentrar todas as regras em uma sequência de `if/elif`.

**Motivo:** isolar algoritmos de cálculo que variam conforme a forma de pagamento.

### 3.2 Decorator — desconto de fidelidade

Arquivo: `src/decorators/pedido_decorators.py`.

`DescontoFidelidadeDecorator` envolve o objeto `Pedido` e acrescenta 5% de desconto quando o carrinho possui duas ou mais pizzas. A classe `Pedido` não precisa ser alterada para conhecer essa promoção.

**Motivo:** acrescentar uma responsabilidade dinamicamente sem criar subclasses de Pedido para cada promoção.

### 3.3 Singleton — conexão com SQLite

Arquivo: `src/repositories/conexao_bd.py`.

`ConexaoBD` sobrescreve `__new__` para fornecer uma única instância compartilhada da conexão durante a execução.

**Motivo:** evitar que cada Repository abra sua própria conexão para o mesmo banco local.

A justificativa completa dos três padrões está no **ADR-002**.

## 4. Fluxo de funcionamento

1. O usuário abre a aplicação pelo `main.py`.
2. A interface carrega pizzas e adicionais por meio do `LojaController`.
3. Ao adicionar um item, o `PedidoService` verifica produto, quantidade e estoque.
4. O carrinho exibe subtotal e o Decorator calcula o desconto de fidelidade quando aplicável.
5. O usuário informa endereço e forma de pagamento.
6. Na finalização, o Service valida novamente o estoque.
7. O Strategy de pagamento calcula o valor final.
8. O Repository atualiza o estoque no SQLite.
9. A interface confirma o pedido ao usuário.

## 5. Alta coesão e baixo acoplamento

A View não executa SQL e não implementa regras de estoque. O Controller atua como intermediário. O Service contém as regras de negócio. O Repository conhece a persistência. Strategy e Decorator isolam regras que variam. Essa divisão reduz dependências diretas e torna cada componente responsável por um conjunto pequeno e relacionado de tarefas.

## 6. Trade-offs assumidos

O uso de várias classes aumenta a estrutura do projeto em comparação com um script único. Para um MVP pequeno, seria possível implementar tudo em menos arquivos, mas isso reduziria a clareza arquitetural e dificultaria a evolução. A aplicação também utiliza SQLite local e Tkinter para manter a execução simples, sem necessidade de servidor web ou infraestrutura externa.

## 7. Divisão do trabalho

| Integrante | Responsabilidade principal |

| Gustavo Sousa da Costa | Bases de Dados & Modelos|
| Racielle Freitas dos Santos | Regras de Negócio & Design Pattern |
| Thiago Henrique Garcia da Paz | interface Gráfica, Entry Point & Documentação|