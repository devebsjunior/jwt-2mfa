## Python

python -m venv env

cd env
cd Scripts
activate

pip install psutil
pip install rich
pip install watchdog
pip install pandas
pip install py-cpuinfo
pip install pySMART

pip install authlib
pip install flask-dance

pip install flask
pip install flask-jwt-extended
pip install sqlalchemy
pip install pymysql
pip install flask-sqlalchemy

pip install flask
pip install flask-sqlalchemy
pip install flask-jwt-extended
pip install pymysql
pip install bcrypt
pip install python-dotenv

pip install flask
pip install flask-sqlalchemy
pip install flask-jwt-extended
pip install pymysql
pip install bcrypt
pip install python-dotenv
pip install psutil


CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    token TEXT,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    data_create DATETIME NOT NULL,
    data_update DATETIME NOT NULL
);


curl -X POST http://localhost:5000/users -H "Content-Type: application/json" -d "{\"username\":\"edson\",\"email\":\"edson@email.com\",\"senha\":\"123456\"}"


===============


 curl -X POST http://localhost:5000/users -H "Content-Type: application/json" -d "{\"username\":\"edson\",\"email\":\"edson@email.com\",\"senha\":\"123456\"}"
{
  "ativo": true,
  "data_create": "2026-07-03T17:37:19",
  "data_update": "2026-07-03T17:37:19",
  "id": 1,
  "token": null,
  "username": "edson"
}


curl http://localhost:5000/users


curl -X POST http://localhost:5000/login -H "Content-Type: application/json" -d '{"username":"edson","senha":"123456"}'
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmcmVzaCI6ZmFsc2UsImlhdCI6MTc4MzEwMTE4MywianRpIjoiNDFjMmRlNmQtNDNiOC00YThlLTlhOGItYjE5NjBjZjM4MTM0IiwidHlwZSI6ImFjY2VzcyIsInN1YiI6IjEiLCJuYmYiOjE3ODMxMDExODMsImNzcmYiOiI5NTA3YzU0MS1mNWI0LTRmMGMtYTA5OS0yZjgyMWVkYTk5MjgiLCJleHAiOjE3ODMxMDIwODN9.HeRuzx5eLo9o3uDks7AWQyg6TmquwVJvk6AjVuilszg"
}

pip install pyotp qrcode[pil]

 ALTER TABLE users ADD COLUMN mfa_secret VARCHAR(64) NULL;


ALTER TABLE users ADD COLUMN mfa_ativo TINYINT(1) NOT NULL DEFAULT 0;