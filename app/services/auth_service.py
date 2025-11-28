from sqlalchemy.orm import Session
from datetime import timedelta
from app.repositories.usuario_repository import UsuarioRepository
from app.utils.security import verificar_contrasena, crear_token_acceso, ACCESS_TOKEN_EXPIRE_MINUTES
from app.schemas.usuario_schema import UsuarioLogin, Token, UsuarioRespuesta
from fastapi import HTTPException, status

class AuthService:
    
    @staticmethod
    def autenticar_usuario(db: Session, credenciales: UsuarioLogin) -> Token:
        # Buscar usuario
        usuario = UsuarioRepository.obtener_por_nombre_usuario(db, credenciales.nombre_usuario)
        
        if not usuario:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verificar contraseña
        if not verificar_contrasena(credenciales.contrasena, usuario.contrasena_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verificar si está activo
        if not usuario.esta_activo:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Usuario inactivo"
            )
        
        # Crear token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = crear_token_acceso(
            data={"sub": usuario.nombre_usuario, "es_admin": usuario.es_admin},
            expires_delta=access_token_expires
        )
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            usuario=UsuarioRespuesta.model_validate(usuario)
        )