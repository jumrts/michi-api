"""Entidade que representa um devedor."""

from dataclasses import dataclass


@dataclass
class Debtor:
    """Representa uma pessoa ou entidade que possui uma dívida com outra pessoa ou entidade.

    Atributos:
        name: str
            O nome do devedor.
        user_id: int
            O ID do usuário que cadastrou o devedor.
        is_me: bool
            Indica se o próprio usuário é o devedor.
    """

    name: str
    user_id: int
    is_me: bool = False
