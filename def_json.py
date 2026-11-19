"""Leitura, gravação e autenticação dos dados."""
import copy
import hashlib
import json
from pathlib import Path

ARQUIVO_DADOS = Path(__file__).with_name("dados.json")
DADOS_INICIAIS = {
    "alunos": {}, "professores": {},
    "administradores": {"admin": {"senha": hashlib.sha256("1234".encode()).hexdigest()}},
}

def gerar_hash(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

def salvar_dados(dados):
    ARQUIVO_DADOS.write_text(json.dumps(dados, indent=4, ensure_ascii=False), encoding="utf-8")

def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        dados = copy.deepcopy(DADOS_INICIAIS)
        salvar_dados(dados)
        return dados
    try:
        dados = json.loads(ARQUIVO_DADOS.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as erro:
        raise RuntimeError("Não foi possível carregar dados.json.") from erro
    for categoria in DADOS_INICIAIS:
        dados.setdefault(categoria, {})
    return dados

def reiniciar_dados():
    salvar_dados(copy.deepcopy(DADOS_INICIAIS))

def login(categoria):
    dados = carregar_dados()
    print("\n--- LOGIN ---")
    nome = input("Usuário: ").strip()
    senha = input("Senha: ")
    usuario = dados.get(categoria, {}).get(nome)
    if usuario is None:
        print("Usuário não encontrado.")
        return None
    if gerar_hash(senha) != usuario.get("senha"):
        print("Senha incorreta.")
        return None
    print("\nLogin realizado com sucesso!")
    return nome
