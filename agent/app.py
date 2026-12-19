import hashlib
import hmac
import secrets
import sqlite3

DB_PATH = "banco_de_dados.db"
PBKDF2_ITERATIONS = 600_000
MIN_ACCEPTED_ITERATIONS = 100_000
MAX_ACCEPTED_ITERATIONS = 1_000_000
MAX_PASSWORD_BYTES = 1_024


def criar_hash_senha(senha: str) -> str:
    """Gera um hash PBKDF2 versionado para armazenar, nunca a senha em texto puro."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    senha_bytes = senha.encode("utf-8")
    if len(senha_bytes) > MAX_PASSWORD_BYTES:
        raise ValueError("A senha excede o tamanho máximo permitido.")

    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha_bytes, salt, PBKDF2_ITERATIONS
    )
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt.hex()}${digest.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Valida hashes PBKDF2; entradas malformadas falham de forma fechada."""
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    senha_bytes = senha.encode("utf-8")
    if len(senha_bytes) > MAX_PASSWORD_BYTES:
        return False

    try:
        algoritmo, iteracoes_texto, salt_hex, digest_hex = hash_armazenado.split("$", 3)
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_hex)
        digest_esperado = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or not MIN_ACCEPTED_ITERATIONS <= iteracoes <= MAX_ACCEPTED_ITERATIONS
        or len(salt) < 16
        or len(digest_esperado) != hashlib.sha256().digest_size
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha_bytes, salt, iteracoes
    )
    return hmac.compare_digest(digest_calculado, digest_esperado)


def fazer_login(usuario: str, senha: str) -> str:
    """Autentica usando consulta parametrizada e hash de senha."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso negado!"

    conexao = sqlite3.connect(DB_PATH)
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso concedido!"
    return "Acesso negado!"