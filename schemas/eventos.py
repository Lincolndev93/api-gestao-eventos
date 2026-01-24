from marshmallow import Schema, fields

class EventoSchema(Schema):
    id = fields.Str(required=False)
    nome = fields.Str(required=True)
    data = fields.Str(required=True)
    local = fields.Str(required=True)
    descricao = fields.Str(required=True)

class EventoSchemaUpdate(Schema):
    nome = fields.Str(required=False)
    data = fields.Str(required=False)
    local = fields.Str(required=False)
    descricao = fields.Str(required=False)
