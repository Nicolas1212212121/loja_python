import tkinter as tk
from tkinter import messagebox
from database.operacoes import autenticar_usuario, cadastrar_cliente

class LoginView:
    def __init__(self, root, on_login_sucesso):
        self.root = root
        self.on_login_sucesso = on_login_sucesso
        self.mostrar_login()

    def limpar_tela(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def mostrar_login(self):
        self.limpar_tela()
        frame = tk.Frame(self.root, pady=50)
        frame.pack()

        tk.Label(frame, text="BEM-VINDO À LOJA", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(frame, text="Usuário:").pack()
        entry_user = tk.Entry(frame)
        entry_user.pack(pady=5)

        tk.Label(frame, text="Senha:").pack()
        entry_pass = tk.Entry(frame, show="*")
        entry_pass.pack(pady=5)

        def tentar_login():
            usuario = autenticar_usuario(entry_user.get(), entry_pass.get())
            if usuario:
                self.on_login_sucesso(usuario)
            else:
                messagebox.showerror("Erro", "Usuário ou senha inválidos!")

        tk.Button(frame, text="Entrar", width=20, bg="#4CAF50", fg="white", command=tentar_login).pack(pady=10)
        tk.Button(frame, text="Entrar como Visitante (Viewer)", width=25, command=lambda: self.on_login_sucesso(None)).pack(pady=5)
        tk.Button(frame, text="Criar Conta de Cliente", width=25, command=self.mostrar_cadastro).pack(pady=5)
        
        tk.Label(frame, text="Logins teste -> Adm: admin / 123 | Cliente: joao / 123", fg="gray").pack(pady=20)

    def mostrar_cadastro(self):
        self.limpar_tela()
        frame = tk.Frame(self.root, pady=50)
        frame.pack()

        tk.Label(frame, text="NOVO CLIENTE", font=("Arial", 14, "bold")).pack(pady=10)

        tk.Label(frame, text="Novo Usuário:").pack()
        entry_user = tk.Entry(frame)
        entry_user.pack(pady=5)

        tk.Label(frame, text="Senha:").pack()
        entry_pass = tk.Entry(frame, show="*")
        entry_pass.pack(pady=5)

        tk.Label(frame, text="Saldo Inicial Fictício (R$):").pack()
        entry_saldo = tk.Entry(frame)
        entry_saldo.insert(0, "1000.00")
        entry_saldo.pack(pady=5)

        def salvar():
            try:
                user = entry_user.get().strip()
                senha = entry_pass.get().strip()
                saldo = float(entry_saldo.get())
                if not user or not senha or saldo < 0:
                    raise ValueError
                
                sucesso, msg = cadastrar_cliente(user, senha, saldo)
                if sucesso:
                    messagebox.showinfo("Sucesso", msg)
                    self.mostrar_login()
                else:
                    messagebox.showerror("Erro", msg)
            except ValueError:
                messagebox.showerror("Erro", "Preencha todos os campos corretamente.")

        tk.Button(frame, text="Cadastrar", bg="#2196F3", fg="white", command=salvar).pack(pady=10)
        tk.Button(frame, text="Voltar", command=self.mostrar_login).pack()
