"""Utilitários para hash e verificação de senhas."""

from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto",
)


def hash_password(password: str) -> str:
    """
    Gera o hash de uma senha.

    Argumentos:
        password: str
            A senha para gerar o hash.

    Retorna:
        str
            O hash da senha.
    """
    if len(password.encode("utf-8")) > 72:
        raise ValueError("A senha deve ter no máximo 72 bytes")

    return pwd_context.hash(password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    """
    Verifica se uma senha corresponde a um hash.

    Argumentos:
        plain_password: str
            A senha em texto puro a ser verificada.
        password_hash: str
            O hash da senha a ser comparado.

    Retorna:
        bool
            True se a senha corresponder ao hash, False caso contrário.
    """
    return pwd_context.verify(plain_password, password_hash)
