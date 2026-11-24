import hashlib
import json
import unicodedata

ARQUIVO_DADOS = "dados.json"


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

def dados_iniciais():
    return {
        "alunos": {},
        "professores": {},
        "administradores": {"admin": {"senha": gerar_hash("1234")}}
    }


def ler_json():
    """Carrega os dados. Se o arquivo não existir, cria com os dados iniciais."""
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        dados = dados_iniciais()
        atualizar_json(dados)
        return dados


def atualizar_json(novos_dados):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(novos_dados, arquivo, indent=4, ensure_ascii=False)


def reiniciar_json():
    atualizar_json(dados_iniciais())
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

def ler_opcao(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        return -1
