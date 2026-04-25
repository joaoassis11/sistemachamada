from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect('presenca.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS presencas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT
    )
    ''')
    
    conn.commit()
    conn.close()

init_db()


@app.route('/presenca', methods=['POST'])
def registrar_presenca():
    data = request.json
    nome = data.get('nome')

    conn = sqlite3.connect('presenca.db')
    cursor = conn.cursor()

    cursor.execute("INSERT INTO presencas (nome) VALUES (?)", (nome,))
    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Presença registrada com sucesso!"})

@app.route('/lista', methods=['GET'])
def listar_presencas():
    conn = sqlite3.connect('presenca.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM presencas")
    dados = cursor.fetchall()

    conn.close()

    return jsonify(dados)

if __name__ == '__main__':
    app.run(debug=True)