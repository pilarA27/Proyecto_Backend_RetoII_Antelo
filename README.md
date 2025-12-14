# Proyecto_Backend_RetoII_Antelo

Proyecto backend desarrollado con FastAPI, PostgreSQL y Docker, que implementa autenticación mediante JWT y operaciones CRUD con eliminación lógica.

Tecnologías utilizadas: 
-Python 3.11+
-FastAPI
-SQLAlchemy
-PostgreSQL 16
-Docker & Docker Compose
-JWT (python-jose)

Para ejecutar la app:

1) Crear archivo .env (si no existe):
DB_HOST=postgres
DB_PORT=5432
DB_NAME=biblioteca
DB_USER=biblioteca_user
DB_PASSWORD=biblioteca_pass
SECRET_KEY=supersecretkey
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

2) Levantar el proyecto con docker:
    docker compose up --build

3) En postman se puede hacer POST /auth/login con los siguientes administradores:

1 | admin@biblioteca.com | admin123
2 | admin2@biblioteca.com | superseguro

Es obligatorio obtener el TOKEN para el resto de funcionalidades

Comandos a probar en POSTMAN:
-LISTAR REGISTROS
GET http://localhost:8000/registros

-CREAR REGISTROS
POST http://localhost:8000/registros

-EDITAR REGISTROS
PUT http://localhost:8000/registros/1

-ELIMINAR REGISTROS
DELETE http://localhost:8000/registros/1
