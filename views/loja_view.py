import tkinter as tk
from tkinter import messagebox, ttk
from database.operacoes import listar_produtos, atualizar_saldo, registrar_compra
from views.popups_adm import (
    abrir_popup_categoria,
    abrir_popup_produto,
    abrir_popup_estoque
)

class LojaView:
    def __init__(self, root, usuario_atual, on_logout):
        self.root = root
        self.usuario_atual = usuario_atual
        self.on_logout = on_logout
        self.montar_tela()

    def limpar_tela(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def montar_tela(self):
        self.limpar_tela()

        # Cabeçalho
        topo = tk.Frame(self.root, bg="#eeeeee", pady=10, padx=10)
        topo.pack(fill="x")

        if self.usuario_atual is None:
            info_texto = "Modo: VISITANTE (Apenas visualização)"
        elif self.usuario_atual["tipo"] == "adm":
            info_texto = f"Modo: ADMINISTRADOR ({self.usuario_atual['username']})"
        else:
            info_texto = f"Cliente: {self.usuario_atual['username']} | Saldo: R$ {self.usuario_atual['saldo']:.2f}"

        self.lbl_info = tk.Label(topo, text=info_texto, font=("Arial", 11, "bold"), bg="#eeeeee")
        self.lbl_info.pack(side="left")

        tk.Button(topo, text="Sair / Trocar Conta", command=self.on_logout).pack(side="right")

        # Tabela de Produtos
        colunas = ("ID", "Produto", "Categoria", "Preço (R$)", "Estoque")
        self.tree = ttk.Treeview(self.root, columns=colunas, show="headings", height=12)
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")
        self.tree.pack(pady=15, padx=15, fill="both")

        self.carregar_produtos()

        # Painel de Ações por Tipo de Usuário
        painel_acoes = tk.Frame(self.root, pady=10)
        painel_acoes.pack()

        if self.usuario_atual is None:
            tk.Label(painel_acoes, text="Faça login como cliente para comprar produtos.", fg="red").pack()

        elif self.usuario_atual["tipo"] == "cliente":
            tk.Label(painel_acoes, text="Qtd para comprar:").pack(side="left", padx=5)
            self.entry_qtd_compra = tk.Entry(painel_acoes, width=5)
            self.entry_qtd_compra.insert(0, "1")
            self.entry_qtd_compra.pack(side="left", padx=5)

            tk.Button(painel_acoes, text="Comprar Selecionado", bg="#4CAF50", fg="white", command=self.comprar_produto).pack(side="left", padx=5)
            tk.Button(painel_acoes, text="+ Adicionar R$ 100 Saldo", command=self.adicionar_saldo).pack(side="left", padx=15)

        elif self.usuario_atual["tipo"] == "adm":
            tk.Button(painel_acoes, text="+ Nova Categoria", command=lambda: abrir_popup_categoria(self.root)).pack(side="left", padx=5)
            tk.Button(painel_acoes, text="+ Novo Produto", command=lambda: abrir_popup_produto(self.root, self.carregar_produtos)).pack(side="left", padx=5)
            tk.Button(painel_acoes, text="Entrada Estoque (+)", bg="#2196F3", fg="white", command=lambda: self.movimentar_estoque(1)).pack(side="left", padx=5)
            tk.Button(painel_acoes, text="Saída Estoque (-)", bg="#FF9800", fg="white", command=lambda: self.movimentar_estoque(-1)).pack(side="left", padx=5)

    def carregar_produtos(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for row in listar_produtos():
            self.tree.insert("", "end", values=(row[0], row[1], row[2], f"{row[3]:.2f}", row[4]))

    def comprar_produto(self):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um produto na tabela.")
            return

        try:
            qtd = int(self.entry_qtd_compra.get())
            if qtd <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Digite uma quantidade válida.")
            return

        item = self.tree.item(selecionado)["values"]
        prod_id, nome, _, preco, estoque = item[0], item[1], item[2], float(item[3]), int(item[4])
        custo_total = preco * qtd

        if qtd > estoque:
            messagebox.showerror("Erro", "Estoque insuficiente!")
            return
        if custo_total > self.usuario_atual["saldo"]:
            messagebox.showerror("Erro", "Saldo insuficiente!")
            return

        novo_saldo = self.usuario_atual["saldo"] - custo_total
        novo_estoque = estoque - qtd

        registrar_compra(self.usuario_atual["id"], novo_saldo, prod_id, novo_estoque)

        self.usuario_atual["saldo"] = novo_saldo
        self.lbl_info.config(text=f"Cliente: {self.usuario_atual['username']} | Saldo: R$ {novo_saldo:.2f}")
        self.carregar_produtos()
        messagebox.showinfo("Sucesso", f"Você comprou {qtd}x {nome} por R$ {custo_total:.2f}!")

    def adicionar_saldo(self):
        novo_saldo = self.usuario_atual["saldo"] + 100.0
        atualizar_saldo(self.usuario_atual["id"], novo_saldo)
        self.usuario_atual["saldo"] = novo_saldo
        self.lbl_info.config(text=f"Cliente: {self.usuario_atual['username']} | Saldo: R$ {novo_saldo:.2f}")

    def movimentar_estoque(self, multiplicador):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um produto na tabela.")
            return

        item = self.tree.item(selecionado)["values"]
        prod_id, estoque_atual = item[0], int(item[4])
        abrir_popup_estoque(self.root, prod_id, estoque_atual, multiplicador, self.carregar_produtos)
