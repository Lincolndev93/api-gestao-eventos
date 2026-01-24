from flask_smorest import Blueprint, abort
from flask.views import MethodView
from db import db
from models.participante import ParticipanteModel
from models.evento import EventoModel
from schemas.participantes import ParticipanteSchema, ParticipanteSchemaUpdate

participante_blp = Blueprint("Participantes", __name__, description="Participantes")

@participante_blp.route("/participantes")
class Participantes(MethodView):

    @participante_blp.response(200, ParticipanteSchema(many=True))
    def get(self):
        return ParticipanteModel.query.all()

    @participante_blp.arguments(ParticipanteSchema)
    @participante_blp.response(201, ParticipanteSchema)
    def post(self, dados):
        if not EventoModel.query.get(dados["evento_id"]):
            abort(404, message="Evento não encontrado")

        p = ParticipanteModel(**dados)
        db.session.add(p)
        db.session.commit()
        return p
