from flask import Flask
from flask_jwt_extended import JWTManager
from config.config import Config
from config.database import db
from controllers.auth_controller import AuthController
from controllers.users_controller import UsersController
from controllers.mfa_controller import MFAController

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
jwt = JWTManager(app)
AuthController.register(app)
UsersController.register(app)
MFAController.register(app)

@app.route("/", methods=["GET"])
def home():

    return {
        "application": "SistemaOS",
        "status": "ONLINE"
    }


if __name__ == "__main__":

    with app.app_context():
        db.create_all()
        print(
            "Banco inicializado com sucesso."
        )
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )