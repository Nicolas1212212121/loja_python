import tkinter as tk
from tkinter import messagebox, ttk
from database.operacoes import (
    listar_categorias,
    criar_categoria,
    criar_produto,
    atualizar_estoque
)

def abrir_popup_categoria(root):
    popup = tk.Toplevel(root)
    popup.title("Nova Categoria")
    popup.geometry("250x130")

    tk.Label(popup, text="Nome da Categoria:").pack(pady=5)
    entry_nome = tk.Entry(popup)
    entry_nome.pack(pady=5)

    def salvar():
        nome = entry_nome.get().strip()
        if not nome:
            return
        sucesso, msg = criar_categoria(nome)
        if sucesso:
            messagebox.showinfo("Sucesso", msg)
            popup.destroy()
        else:
            messagebox.showerror("Erro", msg)

    tk.Button(popup, text="Salvar", command=salvar).pack(pady=10)


def abrir_popup_produto(root, callback_atualizar):
    categorias = listar_categorias()
    if not categorias:
        messagebox.showerror("Erro", "Crie uma categoria primeiro!")
        return

    popup = tk.Toplevel(root)
    popup.title("Novo Produto")
    popup.geometry("300x260")

    mapa_categorias = {nome: cid for cid, nome in categorias}

    tk.Label(popup, text="Nome do Produto:").pack(pady=2)
    entry_nome = tk.Entry(popup)
    entry_nome.pack(pady=2)

    tk.Label(popup, text="Categoria:").pack(pady=2)
    combo_cat = ttk.Combobox(popup, values=list(mapa_categorias.keys()), state="readonly")
    combo_cat.current(0)
    combo_cat.pack(pady=2)

    tk.Label(popup, text="Preço (R$):").pack(pady=2)
    entry_preco = tk.Entry(popup)
    entry_preco.pack(pady=2)

    tk.Label(popup, text="Estoque Inicial:").pack(pady=2)
    entry_estoque = tk.Entry(popup)
    entry_estoque.pack(pady=2)

    def salvar():
        try:
            nome = entry_nome.get().strip()
            cat_id = mapa_categorias[combo_cat.get()]
            preco = float(entry_preco.get())
            estoque = int(entry_estoque.get())

            if not nome or preco < 0 or estoque < 0:
                raise ValueError

            criar_produto(nome, cat_id, preco, estoque)
            callback_atualizar()
            popup.destroy()
        except ValueError:
            messagebox.showerror("Erro", "Verifique os valores digitados.")

    tk.Button(popup, text="Cadastrar Produto", bg="#4CAF50", fg="white", command=salvar).pack(pady=15)


def abrir_popup_estoque(root, prod_id, estoque_atual, multiplicador, callback_atualizar):
    popup = tk.Toplevel(root)
    popup.title("Movimentar Estoque")
    popup.geometry("250x130")

    tk.Label(popup, text="Quantidade:").pack(pady=5)
    entry_qtd = tk.Entry(popup)
    entry_qtd.pack(pady=5)

    def confirmar():
        try:
            qtd = int(entry_qtd.get())
            if qtd <= 0:
                raise ValueError
            novo_estoque = estoque_atual + (qtd * multiplicador)
            if novo_estoque < 0:
                messagebox.showerror("Erro", "O estoque não pode ficar negativo!")
                return

            atualizar_estoque(prod_id, novo_estoque)
            callback_atualizar()
            popup.destroy()
        except ValueError:
            messagebox.showerror("Erro", "Digite um número inteiro válido.")

    tk.Button(popup, text="Confirmar", command=confirmar).pack(pady=10)
