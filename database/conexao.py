import os
import sqlite3

# Garante que a pasta 'data' exista
os.makedirs("data", exist_ok=True)
DB_PATH = os.path.join("data", "loja.db")


def conectar():
    return sqlite3.connect(DB_PATH)


def inicializar_banco():
    conn = conectar()
    cursor = conn.cursor()

    # Tabela de Usuários
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            tipo TEXT NOT NULL,
            saldo REAL DEFAULT 0.0
        )
    """)

    # Tabela de Categorias
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE NOT NULL
        )
    """)

    # Tabela de Produtos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria_id INTEGER,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL,
            FOREIGN KEY (categoria_id) REFERENCES categorias(id)
        )
    """)

    # Dados iniciais para teste (se o banco estiver vazio)
    cursor.execute("SELECT COUNT(*) FROM usuarios")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO usuarios (username, senha, tipo, saldo) VALUES ('admin', '123', 'adm', 0)")
        cursor.execute("INSERT INTO usuarios (username, senha, tipo, saldo) VALUES ('joao', '123', 'cliente', 500.0)")
        
        cursor.execute("INSERT INTO categorias (nome) VALUES ('Eletrônicos')")
        cursor.execute("INSERT INTO categorias (nome) VALUES ('Roupas')")
        
        cursor.execute("INSERT INTO produtos (nome, categoria_id, preco, estoque) VALUES ('Fone Bluetooth', 1, 150.0, 10)")
        cursor.execute("INSERT INTO produtos (nome, categoria_id, preco, estoque) VALUES ('Camiseta Básica', 2, 50.0, 20)")

    conn.commit()
    conn.close()
