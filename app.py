import json
from pathlib import Path


from flask import Flask, jsonify, request


app = Flask(__name__)

ITENS = {}

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "aluno_id": "aluno-5600"
    }), 200


@app.route("/itens/<item_id>", methods=["PUT"])
def upsert_item(item_id):

    dados = request.get_json(silent=True) or {}

    if "nome" not in dados:
        return jsonify({
            "erro": "campo 'nome' obrigatorio"
        }), 400

    ITENS[item_id] = {
        "id": item_id,
        "nome": dados["nome"]
    }

    return jsonify(ITENS[item_id]), 200



@app.route("/resumo-iot", methods=["GET"])
def resumo_iot():
    caminho = Path(__file__).resolve().parent / "resumo_iot.json"

    if not caminho.exists():
        return jsonify({
            "erro": "Resumo IoT ainda nao disponivel",
            "device_id": "sensor-5600"
        }), 404

    with open(caminho, "r", encoding="utf-8") as arquivo:
        resumo = json.load(arquivo)

    return jsonify(resumo), 200




if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
