class Config:

    SECRET_KEY = "sistema-secret"
    JWT_SECRET_KEY = "jwt-secret"
    SQLALCHEMY_DATABASE_URI = ("mysql+pymysql://root:root1@localhost:3310/sistemadb")
    SQLALCHEMY_TRACK_MODIFICATIONS = False