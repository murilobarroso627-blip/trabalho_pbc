import json
import threading
import time
import os
import hashlib

def ler_json():
    global dados

    if not os.path.exists("dados.json"):
        atualizar_json(dados)

    try:
        with open("dados.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except (json.JSONDecodeError, OSError):
        print("Erro ao carregar dados.json.")
        raise

    for categoria in ["alunos", "professores", "administradores"]:
        dados.setdefault(categoria, {})

    return dados


def atualizar_json(novos_dados):
    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(novos_dados, arquivo, indent=4, ensure_ascii=False)

def reiniciar_json():
    dados = {
    "alunos": {},
    "professores": {},
    "administradores": {
        "admin": {
            "senha": hashlib.sha256("1234".encode()).hexdigest()
        }
    }
}
    atualizar_json(dados)


def login(categoria):

    dados = ler_json()

    print("\n--- LOGIN ---")

    nome = input("Usuário: ")
    senha = input("Senha: ")

    if nome not in dados[categoria]:
        print("Usuário não encontrado.")
        return None

    senha_salva = dados[categoria][nome]["senha"]

    if gerar_hash(senha) == senha_salva:
        print("\nLogin realizado com sucesso!")
        return nome

    print("Senha incorreta.")
    return None



def gerar_hash(senha):
    return hashlib.sha256(senha.encode()).hexdigest()