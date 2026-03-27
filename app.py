import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Criar banco
def init_db():
    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            pedido TEXT,
            status TEXT
        )
    ''')

    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()

    conn.close()

    return render_template('index.html', clientes=clientes)

@app.route('/add', methods=['POST'])
def add():
    nome = request.form['nome']
    pedido = request.form['pedido']
    status = request.form['status']

    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()

    cursor.execute("INSERT INTO clientes (nome, pedido, status) VALUES (?, ?, ?)",
                   (nome, pedido, status))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM clientes WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')

# Inicializar banco
init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)