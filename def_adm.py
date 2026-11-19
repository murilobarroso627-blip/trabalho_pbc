import json
import threading
import time
import os
import hashlib

import def_json
import def_professor
import def_alunos

dados = def_json.ler_json()  

def editar_cadastro(categoria):
    nome = input("Nome atual: ")

    if nome not in dados[categoria]:
        print("Cadastro não encontrado.")
        return

    cadastro = dados[categoria][nome]

    print("\n1 - Alterar nome")
    print("2 - Alterar idade")
    print("3 - Alterar curso")
    print("4 - Alterar matrícula")

    if categoria == "professores":
        print("5 - Alterar matéria")

    print("6 - Alterar senha")

    opcao = input("Escolha: ")

    campos = {
        "1": "nome",
        "2": "idade",
        "3": "curso",
        "4": "matricula",
        "5": "materia",
        "6": "senha"
    }

    if opcao not in campos:
        print("Opção inválida.")
        return

    campo = campos[opcao]

    if campo == "nome":
        novo_nome = input("Novo nome: ")

        if novo_nome in dados[categoria]:
            print("Já existe um cadastro com esse nome.")
            return

        dados[categoria][novo_nome] = dados[categoria].pop(nome)

    elif campo == "senha":
        nova_senha = input("Nova senha: ")
        cadastro["senha"] = def_json.gerar_hash(nova_senha)

    elif campo == "materia" and categoria != "professores":
        print("Campo inválido.")
        return

    else:
        cadastro[campo] = input("Novo valor: ")

    def_json.atualizar_json(dados)
    print("Cadastro atualizado!")


def menu_admin():
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====")
        print("1 - Cadastrar professor")
        print("2 - Cadastrar aluno")
        print("3 - Listar professores")
        print("4 - Listar alunos")
        print("5 - Buscar professor")
        print("6 - Buscar aluno")
        print("7 - Editar professor")
        print("8 - Editar aluno")
        print("9 - Adicionar nota")
        print("10 - Editar nota")
        print("11 - Ver notas de aluno")
        print("12 - Reiniciar sistema")
        print("13 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            def_professor.cadastrar_professor()
        elif opcao == "2":
            def_alunos.cadastrar_aluno()
        elif opcao == "3":
            def_professor.listar_professores()
        elif opcao == "4":
            def_alunos.listar_alunos()
        elif opcao == "5":
            def_professor.buscar_professor()
        elif opcao == "6":
            def_alunos.buscar_aluno()
        elif opcao == "7":
            editar_cadastro("professores")
        elif opcao == "8":
            editar_cadastro("alunos")
        elif opcao == "9":
            def_professor.adicionar_nota()
        elif opcao == "10":
            def_professor.editar_nota()
        elif opcao == "11":
            nome = input("Nome do aluno: ")

            if nome in dados["alunos"]:
                def_alunos.ver_notas(nome)
            else:
                print("Aluno não encontrado.")
        elif opcao == "12":
            def_json.reiniciar_json()
        elif opcao == "13":
            break
        else:
            print("Opção inválida.")
