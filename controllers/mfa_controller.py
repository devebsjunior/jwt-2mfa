from flask import jsonify
from services.mfa_service import MFAService


class MFAController:

    @staticmethod
    def register(app):

        app.add_url_rule(
            "/users/<int:user_id>/mfa",
            view_func=MFAController.habilitar,  
            methods=["POST"]
        )

    @staticmethod
    def habilitar(user_id):

        resultado = MFAService.habilitar(
            user_id
        )

        return jsonify(resultado)