"""Arquivo principal do Sistema Escolar. Execute este arquivo para iniciar."""
import threading
import def_json as json
import def_adm as adm
import def_professor as professores
import def_alunos as alunos


def input_com_timeout(prompt, timeout=60):
    resposta = []
    teste = json.ler_opcao("Escolha uma opção: ")
    resposta.append(teste)
    thread = threading.Thread(target=json.ler_opcao, daemon=True)
    thread.start()
    thread.join(timeout)
    if thread.is_alive():
        print("\n[Aviso] 1 minuto de inatividade. Encerrando...")
        return None
    return resposta[0] if resposta else ""


def main():
    json.ler_json()
    while True:
        print("\n========== SISTEMA ESCOLAR ==========")
        print("1 - Administrador\n2 - Professor\n3 - Aluno\n4 - Sair")
        opcao = input_com_timeout("Escolha uma opção: ", timeout=60)
        if opcao is None:
            break
        match opcao:
            case 1:
                nome = json.login("administradores")
                if nome:
                    adm.menu_admin()
            case 2:
                nome = json.login("professores")
                if nome:
                    professores.menu_professor(nome)
            case 3:
                nome = json.login("alunos")
                if nome:
                    alunos.menu_aluno(nome)
            case 4:
                print("Encerrando o sistema...")
                break
            case _:
                print("Opção inválida.")
    print("\nFIM DO SISTEMA!")

main()
