from flask import Flask, jsonify, request
from uuid import uuid4
from db import eventos

app = Flask(__name__)

# Criar evento
@app.route('/eventos', methods=['POST'])
def criar_evento():
    dados = request.json
    evento_id = str(uuid4())

    evento = {
        'id': evento_id,
        'nome': dados.get('nome'),
        'data': dados.get('data'),
        'local': dados.get('local'),
        'descricao': dados.get('descricao')
    }

    eventos.append(evento)
    return jsonify(evento), 201

# Listar eventos
@app.route('/eventos', methods=['GET'])
def listar_eventos():
    return jsonify(eventos)

# Buscar evento por ID
@app.route('/eventos/<id>', methods=['GET'])
def buscar_evento(id):
    for evento in eventos:
        if evento['id'] == id:
            return jsonify(evento)
    return jsonify({'erro': 'Evento não encontrado'}), 404

# Atualizar evento
@app.route('/eventos/<id>', methods=['PUT'])
def atualizar_evento(id):
    dados = request.json
    for evento in eventos:
        if evento['id'] == id:
            evento['nome'] = dados.get('nome', evento['nome'])
            evento['data'] = dados.get('data', evento['data'])
            evento['local'] = dados.get('local', evento['local'])
            evento['descricao'] = dados.get('descricao', evento['descricao'])
            return jsonify(evento)
    return jsonify({'erro': 'Evento não encontrado'}), 404

# Remover evento
@app.route('/eventos/<id>', methods=['DELETE'])
def remover_evento(id):
    for evento in eventos:
        if evento['id'] == id:
            eventos.remove(evento)
            return jsonify({'mensagem': 'Evento removido com sucesso'})
    return jsonify({'erro': 'Evento não encontrado'}), 404

if __name__ == '__main__':
    app.run(debug=True)
