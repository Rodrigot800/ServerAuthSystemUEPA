# backend/server.py
from flask import Flask, request, jsonify

app = Flask(__name__)

# Usuários de exemplo (simulando um banco de dados)
USERS = {
    "rodrigo": "1234",
    "admin": "senha"
}

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    usuario = data.get("usuario")
    senha = data.get("senha")

    if usuario in USERS and USERS[usuario] == senha:
        # Se o login for válido
        return jsonify({"token": f"TOKEN-{usuario}-12345"}), 200
    else:
        return jsonify({"erro": "Usuário ou senha inválidos"}), 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
