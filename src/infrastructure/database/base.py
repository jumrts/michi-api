"""Configuração base para os modelos SQLAlchemy."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base declarativa da qual todos os modelos ORM herdam."""
