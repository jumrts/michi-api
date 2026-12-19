
"""Contrato do repositório de pagamentos."""

from abc import ABC
from abc import abstractmethod

from src.domain.entities.settlement import Settlement


class SettlementRepository(ABC):
    """Define o contrato do repositório de pagamentos."""

    @abstractmethod
    def create(self, income: Settlement) -> None:
        """Cria um novo pagamento no banco de dados."""

    @abstractmethod
    def get(self) -> list[Settlement]:
        """Retorna todos os pagamentos do banco de dados."""

    @abstractmethod
    def get_by_id(self, income_id: int) -> Settlement:
        """Retorna um pagamento pelo seu ID no banco de dados."""

    @abstractmethod
    def delete(self, income_id: int) -> None:
        """Exclui um pagamento do banco de dados."""

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[Settlement]:
        """Retorna todos os pagamentos de um usuário pelo seu ID no banco de dados."""
