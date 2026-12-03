import sqlite3
from database.conexao import conectar

# --- USUÁRIOS ---
def autenticar_usuario(username, senha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, tipo, saldo FROM usuarios WHERE username=? AND senha=?", (username, senha))
    resultado = cursor.fetchone()
    conn.close()
    
    if resultado:
        return {"id": resultado[0], "username": resultado[1], "tipo": resultado[2], "saldo": resultado[3]}
    return None

def cadastrar_cliente(username, senha, saldo):
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (username, senha, tipo, saldo) VALUES (?, ?, 'cliente', ?)", (username, senha, saldo))
        conn.commit()
        conn.close()
        return True, "Conta criada com sucesso!"
    except sqlite3.IntegrityError:
        return False, "Este nome de usuário já existe."

def atualizar_saldo(usuario_id, novo_saldo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET saldo=? WHERE id=?", (novo_saldo, usuario_id))
    conn.commit()
    conn.close()

# --- PRODUTOS E CATEGORIAS ---
def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.id, p.nome, c.nome, p.preco, p.estoque 
        FROM produtos p 
        LEFT JOIN categorias c ON p.categoria_id = c.id
    """)
    produtos = cursor.fetchall()
    conn.close()
    return produtos

def listar_categorias():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM categorias")
    categorias = cursor.fetchall()
    conn.close()
    return categorias

def criar_categoria(nome):
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO categorias (nome) VALUES (?)", (nome,))
        conn.commit()
        conn.close()
        return True, "Categoria criada!"
    except sqlite3.IntegrityError:
        return False, "Essa categoria já existe."

def criar_produto(nome, categoria_id, preco, estoque):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO produtos (nome, categoria_id, preco, estoque) VALUES (?, ?, ?, ?)", 
                   (nome, categoria_id, preco, estoque))
    conn.commit()
    conn.close()

def atualizar_estoque(produto_id, novo_estoque):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE produtos SET estoque=? WHERE id=?", (novo_estoque, produto_id))
    conn.commit()
    conn.close()

def registrar_compra(usuario_id, novo_saldo, produto_id, novo_estoque):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET saldo=? WHERE id=?", (novo_saldo, usuario_id))
    cursor.execute("UPDATE produtos SET estoque=? WHERE id=?", (novo_estoque, produto_id))
    conn.commit()
    conn.close()
