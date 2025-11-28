## CONSTRUIR PROYECTO
docker-compose up --build

SI YA ESTA CONTUIDO, SOLO LEVANTAS CON:docker-compose up
    
DETENER CON: docker-compose down

## TECNOLOGIAS
- python 3.11 + 
- fastapi
- docker y docker-compose
- postgresql 15

## Endpoints disponibles:

POST http://localhost:8000/api/auth/registrar - Registrar usuario
POST http://localhost:8000/api/auth/login - Iniciar sesión
GET http://localhost:8000/api/auth/verificar?token=xxx - Verificar token

## DOCUMENTACION ENDPOINTS
Swagger UI: http://localhost:8000/api/docs
ReDoc: http://localhost:8000/api/redoc

## ARQUITECTURA DE SERVICIOS
autenticacion/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config/
│   │   ├── __init__.py
│   │   └── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── usuario.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── usuario_schema.py
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── usuario_repository.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   └── usuario_service.py
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── auth_controller.py
│   └── utils/
│       ├── __init__.py
│       └── security.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env

## CONFIGURACION 
WSL
Contiene JWT
Argon para encryptar contraseña


