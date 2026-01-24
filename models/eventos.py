from db import db

class EventoModel(db.Model):
    __tablename__ = "eventos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    data = db.Column(db.String(20), nullable=False)
    local = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(200))

    participantes = db.relationship(
        "ParticipanteModel",
        back_populates="evento",
        cascade="all, delete"
    )
