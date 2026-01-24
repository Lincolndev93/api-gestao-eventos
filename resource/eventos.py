from flask_smorest import Blueprint, abort
from flask.views import MethodView
from db import db
from models.evento import EventoModel
from schemas.eventos import EventoSchema, EventoSchemaUpdate

evento_blp = Blueprint("Eventos", __name__, description="Eventos")

@evento_blp.route("/eventos")
class Eventos(MethodView):

    @evento_blp.response(200, EventoSchema(many=True))
    def get(self):
        return EventoModel.query.all()

    @evento_blp.arguments(EventoSchema)
    @evento_blp.response(201, EventoSchema)
    def post(self, dados):
        evento = EventoModel(**dados)
        db.session.add(evento)
        db.session.commit()
        return evento

@evento_blp.route("/eventos/<int:id_evento>")
class EventoId(MethodView):

    @evento_blp.response(200, EventoSchema)
    def get(self, id_evento):
        evento = EventoModel.query.get(id_evento)
        if not evento:
            abort(404, message="Evento não encontrado")
        return evento

    @evento_blp.arguments(EventoSchemaUpdate)
    @evento_blp.response(200, EventoSchema)
    def patch(self, dados, id_evento):
        evento = EventoModel.query.get(id_evento)
        if not evento:
            abort(404)
        for k, v in dados.items():
            setattr(evento, k, v)
        db.session.commit()
        return evento

    @evento_blp.response(200)
    def delete(self, id_evento):
        evento = EventoModel.query.get(id_evento)
        if not evento:
            abort(404)
        db.session.delete(evento)
        db.session.commit()
        return {"message": "Evento removido"}
