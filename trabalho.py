"""Ponto de entrada do Sistema Escolar."""
import def_adm
import def_alunos
import def_json
import def_professor

def main():
    while True:
        print("\n========== SISTEMA ESCOLAR ==========\n1 - Administrador\n2 - Professor\n3 - Aluno\n4 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            nome = def_json.login("administradores")
            if nome: def_adm.menu_admin()
        elif opcao == "2":
            nome = def_json.login("professores")
            if nome: def_professor.menu_professor(nome)
        elif opcao == "3":
            nome = def_json.login("alunos")
            if nome: def_alunos.menu_aluno(nome)
        elif opcao == "4":
            print("Encerrando o sistema...")
            break
        else: print("Opção inválida.")
    print("\nFIM DO SISTEMA!")

if __name__ == "__main__":
    main()
