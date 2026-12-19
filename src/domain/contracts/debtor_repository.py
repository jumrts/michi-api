
"""Contrato do repositório de devedores."""

from abc import ABC
from abc import abstractmethod

from src.domain.entities.settlement import Settlement
from src.domain.entities.task import Task


class DebtorRepository(ABC):
    """Define o contrato do repositório de devedores."""

    @abstractmethod
    def create(self, debtor: Task) -> None:
        """Cria um novo devedor no banco de dados."""

    @abstractmethod
    def get(self) -> list[Task]:
        """Retorna todos os devedores do banco de dados."""

    @abstractmethod
    def get_by_id(self, debtor_id: int) -> Task:
        """Retorna um devedor pelo seu ID no banco de dados."""

    @abstractmethod
    def delete(self, debtor_id: int) -> None:
        """Exclui um devedor do banco de dados."""

    @abstractmethod
    def get_settlemens_by_debtor_id(self, debtor_id: int) -> list[Settlement]:
        """Retorna todos os pagamentos de um devedor pelo seu ID no banco de dados."""
