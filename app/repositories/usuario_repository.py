from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from typing import Optional

class UsuarioRepository:
    
    @staticmethod
    def obtener_por_nombre_usuario(db: Session, nombre_usuario: str) -> Optional[Usuario]:
        return db.query(Usuario).filter(Usuario.nombre_usuario == nombre_usuario).first()
    
    @staticmethod
    def obtener_por_email(db: Session, email: str) -> Optional[Usuario]:
        return db.query(Usuario).filter(Usuario.email == email).first()
    
    @staticmethod
    def obtener_por_id(db: Session, usuario_id: int) -> Optional[Usuario]:
        return db.query(Usuario).filter(Usuario.id == usuario_id).first()
    
    @staticmethod
    def crear(db: Session, usuario: Usuario) -> Usuario:
        db.add(usuario)
        db.commit()
        db.refresh(usuario)
        return usuario
    
    @staticmethod
    def obtener_todos(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Usuario).offset(skip).limit(limit).all()