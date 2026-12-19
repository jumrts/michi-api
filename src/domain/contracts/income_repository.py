"""Contrato do repositório de receitas."""

from abc import ABC
from abc import abstractmethod

from src.domain.entities.income import Income


class IncomeRepository(ABC):
    """Define o contrato do repositório de receitas."""

    @abstractmethod
    def create(self, income: Income) -> None:
        """Cria uma nova receita no banco de dados."""

    @abstractmethod
    def get(self) -> list[Income]:
        """Retorna todas as receitas do banco de dados."""

    @abstractmethod
    def get_by_id(self, income_id: int) -> Income:
        """Retorna uma receita pelo seu ID no banco de dados."""

    @abstractmethod
    def delete(self, income_id: int) -> None:
        """Exclui uma receita do banco de dados."""

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[Income]:
        """Retorna todas as receitas de um usuário pelo seu ID no banco de dados."""
