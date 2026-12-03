import tkinter as tk
from database.conexao import inicializar_banco
from views.login_view import LoginView
from views.loja_view import LojaView

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Estoque e Vendas")
        self.root.geometry("750x500")
        self.iniciar_login()

    def iniciar_login(self):
        LoginView(self.root, on_login_sucesso=self.iniciar_loja)

    def iniciar_loja(self, usuario):
        LojaView(self.root, usuario_atual=usuario, on_logout=self.iniciar_login)

if __name__ == "__main__":
    inicializar_banco()
    root = tk.Tk()
    app = App(root)
    root.mainloop()
