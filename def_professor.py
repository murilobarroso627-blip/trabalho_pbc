import json
import threading
import time
import os
import hashlib

import def_json
import def_adm
import def_alunos

dados = def_json.ler_json()


def cadastrar_professor():
    print("\n--- CADASTRO DE PROFESSOR ---")

    nome = input("Nome do professor: ")

    if nome in dados["professores"]:
        print("Professor já cadastrado!")
        return

    idade = input("Idade: ")
    curso = input("Curso: ")
    matricula = input("Matrícula: ")
    materia = input("Matéria: ")
    senha = input("Senha: ")

    dados["professores"][nome] = {
        "idade": idade,
        "curso": curso,
        "matricula": matricula,
        "materia": materia,
        "senha": def_json.gerar_hash(senha)
    }

    def_json.atualizar_json(dados)
    print("Professor cadastrado com sucesso!")


def listar_professores():
    print("\n--- PROFESSORES CADASTRADOS ---")

    if not dados["professores"]:
        print("Nenhum professor cadastrado.")
        return

    for nome, professor in dados["professores"].items():
        print("-------------------------")
        print("Nome:", nome)
        print("Idade:", professor["idade"])
        print("Curso:", professor["curso"])
        print("Matrícula:", professor["matricula"])
        print("Matéria:", professor["materia"])



def buscar_professor():
    nome = input("Nome do professor: ")

    if nome not in dados["professores"]:
        print("Professor não encontrado.")
        return

    professor = dados["professores"][nome]

    print("\n--- PROFESSOR ENCONTRADO ---")
    print("Nome:", nome)
    print("Idade:", professor["idade"])
    print("Curso:", professor["curso"])
    print("Matrícula:", professor["matricula"])
    print("Matéria:", professor["materia"])



def adicionar_nota():
    nome = input("Nome do aluno: ")

    if nome not in dados["alunos"]:
        print("Aluno não encontrado.")
        return

    materia = input("Matéria: ")

    try:
        nota = float(input("Nota (0 a 10): "))

        if not 0 <= nota <= 10:
            print("A nota precisa estar entre 0 e 10.")
            return

    except ValueError:
        print("Digite uma nota válida.")
        return

    professor = input("Nome do professor responsável: ")

    if professor not in dados["professores"]:
        print("Professor não encontrado.")
        return

    dados["alunos"][nome]["notas"][materia] = {
        "nota": nota,
        "professor": professor
    }

    def_json.atualizar_json(dados)
    print("Nota registrada com sucesso!")


def editar_nota():
    nome = input("Nome do aluno: ")

    if nome not in dados["alunos"]:
        print("Aluno não encontrado.")
        return

    materia = input("Matéria da nota: ")

    notas = dados["alunos"][nome]["notas"]

    if materia not in notas:
        print("Nota não encontrada.")
        return

    try:
        nova_nota = float(input("Nova nota: "))

        if not 0 <= nova_nota <= 10:
            print("A nota deve estar entre 0 e 10.")
            return

    except ValueError:
        print("Nota inválida.")
        return

    notas[materia]["nota"] = nova_nota

    def_json.atualizar_json(dados)
    print("Nota alterada!")



def menu_professor(nome_professor):
    while True:
        print("\n===== ÁREA DO PROFESSOR =====")
        print("Professor:", nome_professor)
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno")
        print("4 - Editar cadastro de aluno")
        print("5 - Adicionar nota")
        print("6 - Editar nota")
        print("7 - Ver cadastro de professor")
        print("8 - Listar outros professores")
        print("9 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            def_alunos.cadastrar_aluno()
        elif opcao == "2":
            def_alunos.listar_alunos()
        elif opcao == "3":
            def_alunos.buscar_aluno()
        elif opcao == "4":
            def_adm.editar_cadastro("alunos")
        elif opcao == "5":
            adicionar_nota()
        elif opcao == "6":
            editar_nota()
        elif opcao == "7":
            buscar_professor(nome_professor)
        elif opcao == "8":
            listar_professores()
        elif opcao == "9":
            break
        else:
            print("Opção inválida.")


