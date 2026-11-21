"""Arquivo principal do Sistema Escolar. Execute este arquivo para iniciar."""
import threading
import def_json
import def_adm
import def_professor
import def_alunos


def input_com_timeout(prompt, timeout=60):
    resposta = []
    def perguntar():
        try:
            resposta.append(input(prompt))
        except EOFError:
            pass
    thread = threading.Thread(target=perguntar, daemon=True)
    thread.start()
    thread.join(timeout)
    if thread.is_alive():
        print("\n[Aviso] 1 minuto de inatividade. Encerrando...")
        return None
    return resposta[0] if resposta else ""


def main():
    def_json.ler_json()
    while True:
        print("\n========== SISTEMA ESCOLAR ==========")
        print("1 - Administrador\n2 - Professor\n3 - Aluno\n4 - Sair")
        opcao = input_com_timeout("Escolha uma opção: ", timeout=60)
        if opcao is None:
            break
        opcao = opcao.strip()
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
    print("\nFIM DO SISTEMA!")


if __name__ == "__main__":
    main()
