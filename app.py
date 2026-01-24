from flask import Flask
from flask_smorest import Api
from resource.eventos import evento_blp

app = Flask(__name__)

app.config["PROPAGATE_EXCEPTIONS"] = True
app.config["API_TITLE"] = "API Gestão de Eventos"
app.config["API_VERSION"] = "v1"
app.config["OPENAPI_VERSION"] = "3.0.3"
app.config["OPENAPI_URL_PREFIX"] = "/"
app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

api = Api(app)
api.register_blueprint(evento_blp)

@app.route("/")
def home():
    return "API Gestão de Eventos rodando"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
