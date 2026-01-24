from db import db

class ParticipanteModel(db.Model):
    __tablename__ = "participantes"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    evento_id = db.Column(
        db.Integer,
        db.ForeignKey("eventos.id"),
        nullable=False
    )

    evento = db.relationship("EventoModel", back_populates="participantes")
