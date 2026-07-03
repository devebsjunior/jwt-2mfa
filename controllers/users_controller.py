from flask import request
from flask import jsonify

from services.users_service import UserService


class UsersController:

    @staticmethod
    def register(app):

        @app.route(
            "/users",
            methods=["POST"]
        )
        def criar():

            dados = request.get_json()

            usuario = UserService.criar_usuario(
                dados.get("username"),
                dados.get("email"),
                dados.get("senha")
            )

            return jsonify(
                usuario.to_dict()
            ), 201

        @app.route(
            "/users",
            methods=["GET"]
        )
        def listar():

            usuarios = UserService.listar()

            return jsonify([
                usuario.to_dict()
                for usuario in usuarios
            ])

        @app.route(
            "/users/<int:user_id>",
            methods=["GET"]
        )
        def buscar(user_id):

            usuario = UserService.buscar(
                user_id
            )

            if not usuario:
                return jsonify(
                    {"erro": "Não encontrado"}
                ), 404

            return jsonify(
                usuario.to_dict()
            )

        @app.route(
            "/users/<int:user_id>",
            methods=["PUT"]
        )
        def atualizar(user_id):

            usuario = UserService.buscar(
                user_id
            )

            if not usuario:
                return jsonify(
                    {"erro": "Não encontrado"}
                ), 404

            dados = request.get_json()

            usuario.username = dados.get(
                "username",
                usuario.username
            )

            usuario = UserService.atualizar(
                usuario
            )

            return jsonify(
                usuario.to_dict()
            )

        @app.route(
            "/users/<int:user_id>",
            methods=["DELETE"]
        )
        def excluir(user_id):

            sucesso = UserService.excluir(
                user_id
            )

            if not sucesso:
                return jsonify(
                    {"erro": "Não encontrado"}
                ), 404

            return jsonify(
                {"mensagem": "Removido"}
            )