import pyotp

from repository.users_repository import (
    UserRepository
)


class MFAService:

    @staticmethod
    def habilitar(user_id):

        user = UserRepository.find_by_id(
            user_id
        )

        secret = pyotp.random_base32()
        user.mfa_secret = secret
        user.mfa_ativo = True
        UserRepository.update()
        totp = pyotp.TOTP(secret)

        uri = totp.provisioning_uri(
            name=user.email,
            issuer_name="SistemaOS"
        )

        return {
            "secret": secret,
            "uri": uri
        }