from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.usuario_schema import UsuarioCrear, UsuarioRespuesta, UsuarioLogin, Token
from app.services.usuario_service import UsuarioService
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Autenticación"])

@router.post("/registrar", response_model=UsuarioRespuesta, status_code=status.HTTP_201_CREATED)
def registrar_usuario(usuario: UsuarioCrear, db: Session = Depends(get_db)):
    """
    Registrar un nuevo usuario administrador
    """
    return UsuarioService.crear_usuario(db, usuario)

@router.post("/login", response_model=Token)
def iniciar_sesion(credenciales: UsuarioLogin, db: Session = Depends(get_db)):
    """
    Iniciar sesión y obtener token JWT
    """
    return AuthService.autenticar_usuario(db, credenciales)

@router.get("/verificar")
def verificar_token(token: str):
    """
    Verificar si un token es válido (endpoint para el microservicio de productos)
    """
    from app.utils.security import verificar_token
    from app.repositories.usuario_repository import UsuarioRepository
    
    nombre_usuario = verificar_token(token)
    if not nombre_usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado"
        )
    
    return {
        "valido": True,
        "nombre_usuario": nombre_usuario,
        "mensaje": "Token válido"
    }