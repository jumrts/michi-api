
"""Entidade que representa um usuário."""

from dataclasses import dataclass


@dataclass
class User:
    """
    Representa um usuário que pode criar e gerenciar tarefas.

    Atributos:
        name: str
            O nome do usuário.
        email: str | None
            O e-mail do usuário.
        password: str | None
            A senha do usuário.
        id: int | None
            O ID do usuário.
    """

    name: str
    email: str | None = None
    password: str | None = None
    id: int | None = None
