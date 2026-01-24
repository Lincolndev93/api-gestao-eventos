from flask_smorest import Blueprint, abort
from flask.views import MethodView
from uuid import uuid4
from db import eventos
from schemas.eventos import EventoSchema, EventoSchemaUpdate

evento_blp = Blueprint(
    "Eventos",
    __name__,
    description="Operações relacionadas a eventos"
)

@evento_blp.route("/eventos")
class Eventos(MethodView):

    @evento_blp.response(200, EventoSchema(many=True))
    def get(self):
        return eventos

    @evento_blp.arguments(EventoSchema)
    @evento_blp.response(201, EventoSchema)
    def post(self, dados):
        evento = {
            "id": str(uuid4()),
            **dados
        }
        eventos.append(evento)
        return evento, 201


@evento_blp.route("/eventos/<string:id_evento>")
class EventoId(MethodView):

    @evento_blp.response(200, EventoSchema)
    def get(self, id_evento):
        for evento in eventos:
            if evento["id"] == id_evento:
                return evento
        abort(404, message="Evento não encontrado")

    @evento_blp.arguments(EventoSchemaUpdate)
    @evento_blp.response(200, EventoSchema)
    def patch(self, dados, id_evento):
        for evento in eventos:
            if evento["id"] == id_evento:
                evento.update(dados)
                return evento
        abort(404, message="Evento não encontrado")

    @evento_blp.response(200)
    def delete(self, id_evento):
        for evento in eventos:
            if evento["id"] == id_evento:
                eventos.remove(evento)
                return {"mensagem": "Evento removido com sucesso"}
        abort(404, message="Evento não encontrado")
