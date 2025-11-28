from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.schemas.usuario_schema import UsuarioCrear
from app.repositories.usuario_repository import UsuarioRepository
from app.utils.security import obtener_hash_contrasena
from fastapi import HTTPException, status

class UsuarioService:
    
    @staticmethod
    def crear_usuario(db: Session, usuario_data: UsuarioCrear) -> Usuario:
        # Verificar si ya existe el usuario
        usuario_existente = UsuarioRepository.obtener_por_nombre_usuario(db, usuario_data.nombre_usuario)
        if usuario_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El nombre de usuario ya está registrado"
            )
        
        # Verificar si ya existe el email
        email_existente = UsuarioRepository.obtener_por_email(db, usuario_data.email)
        if email_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El email ya está registrado"
            )
        
        # Crear el nuevo usuario
        nuevo_usuario = Usuario(
            nombre_usuario=usuario_data.nombre_usuario,
            email=usuario_data.email,
            contrasena_hash=obtener_hash_contrasena(usuario_data.contrasena),
            nombre_completo=usuario_data.nombre_completo,
            es_admin=usuario_data.es_admin
        )
        
        return UsuarioRepository.crear(db, nuevo_usuario)