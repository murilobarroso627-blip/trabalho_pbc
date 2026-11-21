import hashlib
import json
import os
import tempfile
import unicodedata
from pathlib import Path

ARQUIVO_DADOS = Path(__file__).resolve().with_name("dados.json")


def validar_strings(nome):
    """Normaliza e valida strings: somente letras latinas e espaços.

    Aceita letras acentuadas (á, ç, õ etc.) e rejeita números, pontuação,
    símbolos e strings vazias. Retorna a string normalizada ou None.
    """
    nome = unicodedata.normalize("NFC", str(nome)).strip()
    if not nome:
        return None

    for caractere in nome:
        if caractere == " ":
            continue
        if not caractere.isalpha():
            return None
        if not unicodedata.name(caractere, "").startswith("LATIN "):
            return None

    return nome


def ler_json():
    """Carrega sempre a versão atual dos dados do arquivo."""
    if not ARQUIVO_DADOS.exists():
        dados_iniciais = {
            "alunos": {}, "professores": {},
            "administradores": {"admin": {"senha": gerar_hash("1234")}}
        }
        atualizar_json(dados_iniciais)

    try:
        with ARQUIVO_DADOS.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except (json.JSONDecodeError, OSError) as erro:
        raise RuntimeError(f"Não foi possível carregar {ARQUIVO_DADOS}: {erro}") from erro

    if not isinstance(dados, dict):
        raise ValueError("A estrutura de dados.json é inválida.")
    for categoria in ("alunos", "professores", "administradores"):
        dados.setdefault(categoria, {})
    return dados


def atualizar_json(novos_dados):
    """Salva de forma atômica para evitar arquivo parcialmente gravado."""
    ARQUIVO_DADOS.parent.mkdir(parents=True, exist_ok=True)
    fd, temporario = tempfile.mkstemp(
        prefix="dados_", suffix=".tmp", dir=str(ARQUIVO_DADOS.parent)
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as arquivo:
            json.dump(novos_dados, arquivo, indent=4, ensure_ascii=False)
            arquivo.flush()
            os.fsync(arquivo.fileno())
        os.replace(temporario, ARQUIVO_DADOS)
    except Exception:
        try:
            os.unlink(temporario)
        except OSError:
            pass
        raise


def reiniciar_json():
    dados = {
        "alunos": {},
        "professores": {},
        "administradores": {"admin": {"senha": gerar_hash("1234")}}
    }
    atualizar_json(dados)
    print("Sistema reiniciado. Login padrão: admin / 1234")


def gerar_hash(senha):
    return hashlib.sha256(str(senha).encode("utf-8")).hexdigest()


def login(categoria):
    dados = ler_json()
    print("\n--- LOGIN ---")
    matricula = input("Matrícula: ").strip()
    senha = input("Senha: ")
    cadastro = dados[categoria].get(matricula)
    if cadastro is None:
        print("Usuário não encontrado.")
        return None
    if gerar_hash(senha) == cadastro.get("senha"):
        print("\nLogin realizado com sucesso!")
        return matricula
    print("Senha incorreta.")
    return None
