from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = 'segredo_super_seguro'

# -----------------------------
# BANCO
# -----------------------------
def conectar():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = conectar()
    cursor = conn.cursor()
    
    # Usuários
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        email TEXT UNIQUE,
        senha TEXT
    )
    """)

    # Chamados
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chamados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT,
        problema TEXT,
        prioridade TEXT,
        status TEXT DEFAULT 'Aberto'
    )
    """)

    conn.commit()
    conn.close()

def criar_admin():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE email=?", ("admin@admin.com",))
    if not cursor.fetchone():
        cursor.execute("""
        INSERT INTO usuarios (nome, email, senha)
        VALUES (?, ?, ?)
        """, ("Admin", "admin@admin.com", "1234"))
        conn.commit()

    conn.close()

# -----------------------------
# LOGIN
# -----------------------------
@app.route('/login', methods=['GET', 'POST'], strict_slashes=False)
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM usuarios WHERE email=? AND senha=?",
            (email, senha)
        )
        user = cursor.fetchone()

        conn.close()

        if user:
            session['user'] = user['nome']
            return redirect(url_for('index'))
        else:
            return "Login inválido"

    return render_template('login.html')

# -----------------------------
# CADASTRO
# -----------------------------
@app.route('/cadastro', methods=['GET', 'POST'], strict_slashes=False)
def cadastro():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')

        conn = conectar()
        cursor = conn.cursor()

        try:
            cursor.execute("""
            INSERT INTO usuarios (nome, email, senha)
            VALUES (?, ?, ?)
            """, (nome, email, senha))
            conn.commit()
            return redirect(url_for('login'))
        except:
            return "Erro: e-mail já cadastrado"
        finally:
            conn.close()

    return render_template('cadastro.html')

# -----------------------------
# LOGOUT
# -----------------------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# -----------------------------
# INDEX
# -----------------------------
@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chamados")
    chamados = cursor.fetchall()

    conn.close()

    return render_template('index.html', chamados=chamados)

# -----------------------------
# NOVO CHAMADO
# -----------------------------
@app.route('/novo', methods=['POST'], strict_slashes=False)
def novo_chamado():
    if 'user' not in session:
        return redirect(url_for('login'))

    usuario = request.form.get('usuario')
    problema = request.form.get('problema')
    prioridade = request.form.get('prioridade')

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chamados (usuario, problema, prioridade, status)
    VALUES (?, ?, ?, ?)
    """, (usuario, problema, prioridade, 'Aberto'))

    conn.commit()
    conn.close()

    return redirect(url_for('index'))

# -----------------------------
# FECHAR CHAMADO
# -----------------------------
@app.route('/fechar/<int:id>', strict_slashes=False)
def fechar_chamado(id):
    if 'user' not in session:
        return redirect(url_for('login'))

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("UPDATE chamados SET status='Fechado' WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for('index'))

# -----------------------------
# START
# -----------------------------
if __name__ == '__main__':
    init_db()
    criar_admin()
    app.run(debug=True)  # 👈 Porta padrão 5000