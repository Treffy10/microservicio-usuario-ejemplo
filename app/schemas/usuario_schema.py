from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class UsuarioBase(BaseModel):
    nombre_usuario: str
    email: EmailStr
    nombre_completo: Optional[str] = None

class UsuarioCrear(UsuarioBase):
    contrasena: str
    es_admin: bool = True

class UsuarioRespuesta(UsuarioBase):
    id: int
    es_admin: bool
    esta_activo: bool
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True

class UsuarioLogin(BaseModel):
    nombre_usuario: str
    contrasena: str

class Token(BaseModel):
    access_token: str
    token_type: str
    usuario: UsuarioRespuesta

class TokenData(BaseModel):
    nombre_usuario: Optional[str] = None