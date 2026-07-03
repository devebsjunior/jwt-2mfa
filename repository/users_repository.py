from config.database import db
from models.users import User


class UserRepository:

    @staticmethod
    def save(user):
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def find_all():
        return User.query.all()

    @staticmethod
    def find_by_id(user_id):
        return User.query.get(user_id)

    @staticmethod
    def find_by_username(username):
        return User.query.filter_by(
            username=username
        ).first()

    @staticmethod
    def find_by_token(token):
        return User.query.filter_by(
            token=token
        ).first()

    @staticmethod
    def delete(user):
        db.session.delete(user)
        db.session.commit()
