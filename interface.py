import tkinter as tk
from tkinter import ttk, messagebox
from src.controllers.loja_controller import LojaController

class PizzariaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Pizzaria — Pedido Interativo')
        self.geometry('1120x720')
        self.minsize(980, 650)
        self.controller = LojaController()
        self.pedido = self.controller.criar_pedido('Cliente', '')

        self._configurar_estilo()
        self._criar_layout()
        self._carregar_produtos()
        self._atualizar_carrinho()

    def _configurar_estilo(self):
        style = ttk.Style(self)
        try:
            style.theme_use('clam')
        except tk.TclError:
            pass
        style.configure('Title.TLabel', font=('Segoe UI', 22, 'bold'))
        style.configure('Section.TLabel', font=('Segoe UI', 12, 'bold'))
        style.configure('Total.TLabel', font=('Segoe UI', 16, 'bold'))
        style.configure('Accent.TButton', font=('Segoe UI', 10, 'bold'), padding=8)

    def _criar_layout(self):
        topo = ttk.Frame(self, padding=(18, 14))
        topo.pack(fill='x')
        ttk.Label(topo, text='🍕 Pizzaria', style='Title.TLabel').pack(side='left')
        ttk.Label(topo, text='Monte seu pedido de forma simples e rápida').pack(side='left', padx=16, pady=(8, 0))

        corpo = ttk.Frame(self, padding=(18, 0, 18, 18))
        corpo.pack(fill='both', expand=True)
        corpo.columnconfigure(0, weight=3)
        corpo.columnconfigure(1, weight=2)
        corpo.rowconfigure(0, weight=1)

        esquerda = ttk.Frame(corpo)
        esquerda.grid(row=0, column=0, sticky='nsew', padx=(0, 12))
        direita = ttk.Frame(corpo)
        direita.grid(row=0, column=1, sticky='nsew')

        cliente_box = ttk.LabelFrame(esquerda, text='Cliente', padding=10)
        cliente_box.pack(fill='x', pady=(0, 10))
        ttk.Label(cliente_box, text='Nome:').pack(side='left')
        self.nome_var = tk.StringVar(value='Cliente')
        ttk.Entry(cliente_box, textvariable=self.nome_var).pack(side='left', fill='x', expand=True, padx=(8, 0))

        self.notebook = ttk.Notebook(esquerda)
        self.notebook.pack(fill='both', expand=True)
        self.tab_pizzas = ttk.Frame(self.notebook, padding=10)
        self.tab_adicionais = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.tab_pizzas, text='Pizzas')
        self.notebook.add(self.tab_adicionais, text='Adicionais')

        self.tree_pizzas = self._criar_tabela_produtos(self.tab_pizzas)
        self.tree_adicionais = self._criar_tabela_produtos(self.tab_adicionais)

        botoes = ttk.Frame(esquerda)
        botoes.pack(fill='x', pady=(10, 0))
        ttk.Label(botoes, text='Quantidade:').pack(side='left')
        self.qtd_var = tk.IntVar(value=1)
        ttk.Spinbox(botoes, from_=1, to=99, width=5, textvariable=self.qtd_var).pack(side='left', padx=8)
        ttk.Button(botoes, text='Adicionar ao carrinho', style='Accent.TButton', command=self._adicionar_selecionado).pack(side='left')

        carrinho_box = ttk.LabelFrame(direita, text='Seu pedido', padding=10)
        carrinho_box.pack(fill='both', expand=True)
        self.tree_carrinho = ttk.Treeview(carrinho_box, columns=('qtd','nome','subtotal'), show='headings', height=12)
        self.tree_carrinho.heading('qtd', text='Qtd.')
        self.tree_carrinho.heading('nome', text='Item')
        self.tree_carrinho.heading('subtotal', text='Subtotal')
        self.tree_carrinho.column('qtd', width=55, anchor='center')
        self.tree_carrinho.column('nome', width=220)
        self.tree_carrinho.column('subtotal', width=90, anchor='e')
        self.tree_carrinho.pack(fill='both', expand=True)

        ttk.Button(carrinho_box, text='Remover selecionado', command=self._remover_item).pack(anchor='e', pady=(8, 0))

        resumo = ttk.Frame(direita, padding=(4, 10))
        resumo.pack(fill='x')
        self.subtotal_var = tk.StringVar(value='Subtotal: R$ 0,00')
        self.desconto_var = tk.StringVar(value='Desconto: R$ 0,00')
        self.total_var = tk.StringVar(value='Total: R$ 0,00')
        ttk.Label(resumo, textvariable=self.subtotal_var).pack(anchor='e')
        ttk.Label(resumo, textvariable=self.desconto_var).pack(anchor='e')
        ttk.Label(resumo, textvariable=self.total_var, style='Total.TLabel').pack(anchor='e', pady=(3,0))

        entrega = ttk.LabelFrame(direita, text='Entrega e pagamento', padding=10)
        entrega.pack(fill='x')
        ttk.Label(entrega, text='Endereço de entrega:').grid(row=0, column=0, sticky='w')
        self.endereco_var = tk.StringVar()
        ttk.Entry(entrega, textvariable=self.endereco_var).grid(row=1, column=0, columnspan=3, sticky='ew', pady=(3,8))

        ttk.Label(entrega, text='Pagamento:').grid(row=2, column=0, sticky='w')
        self.pagamento_var = tk.StringVar(value='pix')
        cmb = ttk.Combobox(entrega, values=['pix','cartao','boleto'], state='readonly', textvariable=self.pagamento_var, width=14)
        cmb.grid(row=3, column=0, sticky='w', pady=(3,8))
        cmb.bind('<<ComboboxSelected>>', lambda e: self._alternar_parcelas())

        ttk.Label(entrega, text='Parcelas:').grid(row=2, column=1, sticky='w', padx=(12,0))
        self.parcelas_var = tk.IntVar(value=1)
        self.spin_parcelas = ttk.Spinbox(entrega, from_=1, to=12, width=6, textvariable=self.parcelas_var, state='disabled')
        self.spin_parcelas.grid(row=3, column=1, sticky='w', padx=(12,0), pady=(3,8))
        entrega.columnconfigure(0, weight=1)

        self.status_var = tk.StringVar(value='Adicione pelo menos uma pizza.')
        ttk.Label(direita, textvariable=self.status_var, wraplength=380).pack(fill='x', pady=(8,6))
        ttk.Button(direita, text='Finalizar pedido', style='Accent.TButton', command=self._finalizar).pack(fill='x')

    def _criar_tabela_produtos(self, parent):
        tree = ttk.Treeview(parent, columns=('nome','preco','estoque'), show='headings')
        tree.heading('nome', text='Produto')
        tree.heading('preco', text='Preço')
        tree.heading('estoque', text='Estoque')
        tree.column('nome', width=320)
        tree.column('preco', width=90, anchor='e')
        tree.column('estoque', width=70, anchor='center')
        tree.pack(fill='both', expand=True)
        tree.bind('<Double-1>', lambda e: self._adicionar_selecionado())
        return tree

    @staticmethod
    def _moeda(valor):
        return f'R$ {valor:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

    def _carregar_produtos(self):
        for tree in (self.tree_pizzas, self.tree_adicionais):
            for item in tree.get_children():
                tree.delete(item)
        for p in self.controller.exibir_pizzas():
            self.tree_pizzas.insert('', 'end', iid=str(p.id), values=(p.nome, self._moeda(p.preco), p.estoque))
        for p in self.controller.exibir_adicionais():
            self.tree_adicionais.insert('', 'end', iid=str(p.id), values=(p.nome, self._moeda(p.preco), p.estoque))

    def _arvore_atual(self):
        return self.tree_pizzas if self.notebook.index(self.notebook.select()) == 0 else self.tree_adicionais

    def _adicionar_selecionado(self):
        tree = self._arvore_atual()
        selecao = tree.selection()
        if not selecao:
            messagebox.showinfo('Selecione um item', 'Escolha um produto no cardápio.')
            return
        try:
            quantidade = int(self.qtd_var.get())
            produto_id = int(selecao[0])
            self.controller.adicionar_item(self.pedido, produto_id, quantidade)
            self._atualizar_carrinho()
        except Exception as exc:
            messagebox.showerror('Não foi possível adicionar', str(exc))

    def _remover_item(self):
        selecao = self.tree_carrinho.selection()
        if not selecao:
            return
        indice = int(selecao[0])
        self.controller.remover_item(self.pedido, indice)
        self._atualizar_carrinho()

    def _atualizar_carrinho(self):
        for item in self.tree_carrinho.get_children():
            self.tree_carrinho.delete(item)
        for i, item in enumerate(self.pedido.itens):
            self.tree_carrinho.insert('', 'end', iid=str(i), values=(item.quantidade, item.produto.nome, self._moeda(item.subtotal)))

        pedido_exibicao, _ = self.controller.aplicar_desconto_fidelidade(self.pedido)
        self.subtotal_var.set(f'Subtotal: {self._moeda(pedido_exibicao.subtotal)}')
        self.desconto_var.set(f'Desconto fidelidade: -{self._moeda(pedido_exibicao.desconto)}')
        self.total_var.set(f'Total: {self._moeda(pedido_exibicao.total)}')
        if self.pedido.quantidade_pizzas() >= 2:
            self.status_var.set('✓ Desconto de fidelidade de 5% aplicado (2 ou mais pizzas).')
        elif self.pedido.quantidade_pizzas() == 1:
            self.status_var.set('Adicione mais 1 pizza para receber 5% de desconto.')
        else:
            self.status_var.set('Adicione pelo menos uma pizza.')

    def _alternar_parcelas(self):
        if self.pagamento_var.get() == 'cartao':
            self.spin_parcelas.configure(state='normal')
        else:
            self.parcelas_var.set(1)
            self.spin_parcelas.configure(state='disabled')

    def _finalizar(self):
        self.pedido.cliente = self.nome_var.get().strip() or 'Cliente'
        self.pedido.endereco = self.endereco_var.get().strip()
        forma = self.pagamento_var.get()
        parcelas = int(self.parcelas_var.get()) if forma == 'cartao' else 1
        try:
            valor_final = self.controller.fechar_pedido(self.pedido, forma, parcelas)
        except Exception as exc:
            messagebox.showerror('Pedido não finalizado', str(exc))
            return

        msg = (
            f'Pedido finalizado com sucesso!\n\n'
            f'Cliente: {self.pedido.cliente}\n'
            f'Entrega: {self.pedido.endereco}\n'
            f'Pagamento: {forma.upper()}' + (f' - {parcelas}x' if forma == 'cartao' else '') + '\n'
            f'Valor final: {self._moeda(valor_final)}'
        )
        messagebox.showinfo('Pedido confirmado', msg)
        self.pedido = self.controller.criar_pedido(self.nome_var.get().strip() or 'Cliente', '')
        self.endereco_var.set('')
        self._carregar_produtos()
        self._atualizar_carrinho()

if __name__ == '__main__':
    PizzariaApp().mainloop()
