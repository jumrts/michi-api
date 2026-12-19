"""Entidade que representa uma categoria."""

from dataclasses import dataclass


@dataclass
class Category:
    """Representa uma categoria.

    Atributos:
        name: str
            O nome da categoria.
        user_id: int
            O ID do usuário que criou a categoria.
    """

    name: str
    user_id: int
