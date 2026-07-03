import bcrypt

from models.users import User
from repository.users_repository import (
    UserRepository
)

class UserService:

    @staticmethod
    def criar_usuario(
        username,
        email,
        senha
    ):

        existe = UserRepository.find_by_username(
            username
        )

        if existe:
            raise Exception(
                "Usuário já existe"
            )

        senha_hash = bcrypt.hashpw(
            senha.encode(),
            bcrypt.gensalt()
        ).decode()

        user = User(
            username=username,
            email=email,
            senha=senha_hash,
            ativo=True
        )

        return UserRepository.save(
            user
        )

    @staticmethod
    def listar():
        return UserRepository.find_all()

    @staticmethod
    def buscar(user_id):
        return UserRepository.find_by_id(
            user_id
        )

    @staticmethod
    def desativar(user_id):
        user = UserRepository.find_by_id(
            user_id
        )

        if user:
            user.ativo = False
            UserRepository.update()
        return user
 
 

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

        senha_valida = bcrypt.checkpw(
            senha.encode(),
            user.senha.encode()
        )

        if not senha_valida:
            return None

        return user
 