import json
import threading
import time
import os
import hashlib
import def_json, def_adm, def_alunos, def_professor

tempo_esgotado = False


def input_com_timeout(prompt, timeout=60):
    global tempo_esgotado
    resposta = []

    def perguntar():
        try:
            resposta.append(input(prompt))
        except EOFError:
            pass

    t = threading.Thread(target=perguntar)
    t.daemon = True
    t.start()
    t.join(timeout)

    if t.is_alive():
        tempo_esgotado = True
        print("\n[Aviso] 1 minuto de inatividade. Encerrando...")
        return None

    return resposta[0] if resposta else ""

dados = {
    "alunos": {},
    "professores": {},
    "administradores": {
        "admin": {
            "senha": hashlib.sha256("1234".encode()).hexdigest()
        }
    }
}

def_json.ler_json()

while True:
    print("\n========== SISTEMA ESCOLAR ==========")
    print("1 - Administrador")
    print("2 - Professor")
    print("3 - Aluno")
    print("4 - Sair")

    opcao = input_com_timeout(
        "Escolha uma opção: ",
        timeout=60
    )

    if tempo_esgotado:
        break

    if opcao == "1":
        nome = def_json.login("administradores")
        if nome:
            def_adm.menu_admin()

    elif opcao == "2":
        nome = def_json.login("professores")
        if nome:
            def_professor.menu_professor(nome)

    elif opcao == "3":
        nome = def_json.login("alunos")
        if nome:
            def_alunos.menu_aluno(nome)

    elif opcao == "4":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida.")

    if tempo_esgotado:
        break

print("\nFIM DO SISTEMA!")

