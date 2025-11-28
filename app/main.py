from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.database import engine, Base
from app.controllers import auth_controller

# Crear las tablas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Microservicio de Autenticación",
    description="API para gestión de usuarios y autenticación con JWT",
    version="1.0.0",
    docs_url="/api/docs",  # Swagger UI
    redoc_url="/api/redoc",  # ReDoc
    openapi_url="/api/openapi.json"  # OpenAPI Schema
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth_controller.router)

@app.get("/", tags=["Root"])
def root():
    return {
        "mensaje": "Microservicio de Autenticación",
        "version": "1.0.0",
        "estado": "activo",
        "documentacion": {
            "swagger": "http://localhost:8000/api/docs",
            "redoc": "http://localhost:8000/api/redoc",
            "openapi": "http://localhost:8000/api/openapi.json"
        }
    }

@app.get("/health", tags=["Health"])
def health_check():
    return {"estado": "saludable"}