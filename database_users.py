import sqlite3


# ==========================
# CONEXÃO COM BANCO
# ==========================

def conectar():

    conn = sqlite3.connect("usuarios.db")

    return conn


# ==========================
# CRIAR TABELA DE USUÁRIOS
# ==========================

def criar_tabela():

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS usuarios (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        usuario TEXT UNIQUE NOT NULL,

        senha TEXT NOT NULL

    )

    """)

    conn.commit()

    conn.close()


# ==========================
# CRIAR USUÁRIO
# ==========================

def criar_usuario(usuario, senha):

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(

        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",

        (usuario, senha)

    )

    conn.commit()

    conn.close()


# ==========================
# BUSCAR USUÁRIO
# ==========================

def buscar_usuario(usuario):

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(

        "SELECT * FROM usuarios WHERE usuario = ?",

        (usuario,)

    )

    user = cursor.fetchone()

    conn.close()

    return user