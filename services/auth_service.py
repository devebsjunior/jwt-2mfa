import bcrypt

from flask_jwt_extended import (
    create_access_token
)

from repository.users_repository import (
    UserRepository
)


class AuthService:

    @staticmethod
    def login(username, senha):

        user = UserRepository.find_by_username(
            username
        )

        if not user:
            return None

        if not bcrypt.checkpw(
            senha.encode(),
            user.senha.encode()
        ):
            return None

        token = create_access_token(
            identity=user.id
        )

        return token
 
    @staticmethod
    def login(
        username,
        senha
    ):

        user = UserRepository.find_by_username(
            username
        )

        if not user:
            return None

        if not bcrypt.checkpw(
            senha.encode(),
            user.senha.encode()
        ):
            return None

        token = create_access_token(
            identity=str(user.id)
        )

        return token