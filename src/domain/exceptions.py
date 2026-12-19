
"""Exceções da aplicação."""


class NotFoundError(Exception):
    """Lançada quando uma entidade não é encontrada."""


class AlreadyExistsError(Exception):
    """Lançada ao tentar criar uma entidade que já existe."""


class InvalidCredentialsError(Exception):
    """Lançada quando as credenciais são inválidas."""
