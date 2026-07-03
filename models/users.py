from datetime import datetime
from config.database import db

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    username = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )

    email = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    senha = db.Column(
        db.String(255),
        nullable=False
    )

    token = db.Column(
        db.Text,
        nullable=True
    )

    ativo = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    data_create = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    data_update = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    mfa_secret = db.Column(
        db.String(64),
        nullable=True
    )

    mfa_ativo = db.Column(
        db.Boolean,
        default=False
    )

    def __repr__(self):
        return f"<User {self.username}>"

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "ativo": self.ativo,
            "mfa_ativo": self.mfa_ativo,
            "data_create": self.data_create.isoformat()
            if self.data_create else None,
            "data_update": self.data_update.isoformat()
            if self.data_update else None
        }