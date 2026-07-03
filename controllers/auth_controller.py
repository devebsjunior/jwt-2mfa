from flask import request
from flask import jsonify
from services.auth_service import AuthService

 
class AuthController:

    @staticmethod
    def register(app):

        app.add_url_rule(
            "/login",
            view_func=AuthController.login,
            methods=["POST"]
        )

    @staticmethod
    def login():

        dados = request.get_json()
        if not dados:
            return jsonify(
                {"erro": "Payload inválido"}
            ), 400
        username = dados.get("username")
        senha = dados.get("senha")
        if not username or not senha:
            return jsonify(
                {
                    "erro": "Username e senha são obrigatórios"
                }
            ), 400

        token = AuthService.login(
            username,
            senha
        )

        if not token:
            return jsonify(
                {
                    "erro": "Usuário ou senha inválidos"
                }
            ), 401

        return jsonify(
            {
                "token": token
            }
        ), 200