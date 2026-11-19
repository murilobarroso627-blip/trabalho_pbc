import json
import threading
import time
import os
import hashlib

import def_json
import def_professor
import def_adm

dados = def_json.ler_json()


def cadastrar_aluno():
    print("\n--- CADASTRO DE ALUNO ---")

    nome = input("Nome: ")

    if nome in dados["alunos"]:
        print("Aluno já cadastrado!")
        return

    idade = input("Idade: ")
    curso = input("Curso: ")
    matricula = input("Matrícula: ")
    senha = input("Senha: ")

    dados["alunos"][nome] = {
        "idade": idade,
        "curso": curso,
        "matricula": matricula,
        "senha": def_json.gerar_hash(senha),
        "notas": {}
    }

    def_json.atualizar_json(dados)
    print("Aluno cadastrado com sucesso!")

def menu_aluno(nome):
    while True:
        print("\n===== ÁREA DO ALUNO =====")
        print("Aluno:", nome)
        print("1 - Ver meu cadastro")
        print("2 - Ver minhas notas")
        print("3 - Ver meus professores")
        print("4 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            aluno = dados["alunos"][nome]

            print("\n--- MEU CADASTRO ---")
            print("Nome:", nome)
            print("Idade:", aluno["idade"])
            print("Curso:", aluno["curso"])
            print("Matrícula:", aluno["matricula"])

        elif opcao == "2":
            ver_notas(nome)

        elif opcao == "3":
            notas = dados["alunos"][nome]["notas"]

            if not notas:
                print("Nenhum professor vinculado às suas matérias.")
            else:
                print("\n--- MEUS PROFESSORES ---")

                for materia, info in notas.items():
                    print("Matéria:", materia)
                    print("Professor:", info["professor"])

        elif opcao == "4":
            break
        else:
            print("Opção inválida.")



def listar_alunos():
    print("\n--- ALUNOS CADASTRADOS ---")

    if not dados["alunos"]:
        print("Nenhum aluno cadastrado.")
        return

    for nome, aluno in dados["alunos"].items():
        print("-------------------------")
        print("Nome:", nome)
        print("Idade:", aluno["idade"])
        print("Curso:", aluno["curso"])
        print("Matrícula:", aluno["matricula"])


def buscar_aluno():
    nome = input("Nome do aluno: ")

    if nome not in dados["alunos"]:
        print("Aluno não encontrado.")
        return

    aluno = dados["alunos"][nome]

    print("\n--- ALUNO ENCONTRADO ---")
    print("Nome:", nome)
    print("Idade:", aluno["idade"])
    print("Curso:", aluno["curso"])
    print("Matrícula:", aluno["matricula"])


def ver_notas(nome):
    aluno = dados["alunos"][nome]

    print("\n--- NOTAS DO ALUNO ---")

    if not aluno["notas"]:
        print("Nenhuma nota cadastrada.")
        return

    for materia, informacao in aluno["notas"].items():
        print("-------------------------")
        print("Matéria:", materia)
        print("Nota:", informacao["nota"])
        print("Professor:", informacao["professor"])

