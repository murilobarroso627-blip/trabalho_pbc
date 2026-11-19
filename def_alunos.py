"""Funções relacionadas aos alunos."""
import def_json

def cadastrar_aluno():
    dados = def_json.carregar_dados()
    print("\n--- CADASTRO DE ALUNO ---")
    nome = input("Nome: ").strip()
    if not nome:
        print("O nome não pode ficar vazio.")
        return
    if nome in dados["alunos"]:
        print("Aluno já cadastrado!")
        return
    dados["alunos"][nome] = {
        "idade": input("Idade: ").strip(), "curso": input("Curso: ").strip(),
        "matricula": input("Matrícula: ").strip(),
        "senha": def_json.gerar_hash(input("Senha: ")), "notas": {},
    }
    def_json.salvar_dados(dados)
    print("Aluno cadastrado com sucesso!")

def listar_alunos():
    alunos = def_json.carregar_dados()["alunos"]
    print("\n--- ALUNOS CADASTRADOS ---")
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    for nome, aluno in alunos.items():
        print("-------------------------")
        print(f"Nome: {nome}\nIdade: {aluno.get('idade', '')}\nCurso: {aluno.get('curso', '')}\nMatrícula: {aluno.get('matricula', '')}")

def buscar_aluno():
    exibir_cadastro(input("Nome do aluno: ").strip())

def exibir_cadastro(nome):
    aluno = def_json.carregar_dados()["alunos"].get(nome)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    print("\n--- ALUNO ENCONTRADO ---")
    print(f"Nome: {nome}\nIdade: {aluno.get('idade', '')}\nCurso: {aluno.get('curso', '')}\nMatrícula: {aluno.get('matricula', '')}")

def ver_notas(nome):
    aluno = def_json.carregar_dados()["alunos"].get(nome)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    notas = aluno.get("notas", {})
    print("\n--- NOTAS DO ALUNO ---")
    if not notas:
        print("Nenhuma nota cadastrada.")
        return
    for materia, info in notas.items():
        print(f"{materia}: {info.get('nota', '')} | Professor: {info.get('professor', '')}")

def listar_professores_do_aluno(nome):
    aluno = def_json.carregar_dados()["alunos"].get(nome)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    notas = aluno.get("notas", {})
    if not notas:
        print("Nenhum professor vinculado às suas matérias.")
        return
    print("\n--- MEUS PROFESSORES ---")
    for materia, info in notas.items():
        print(f"{materia}: {info.get('professor', '')}")

def menu_aluno(nome):
    while True:
        print(f"\n===== ÁREA DO ALUNO =====\nAluno: {nome}\n1 - Ver meu cadastro\n2 - Ver minhas notas\n3 - Ver meus professores\n4 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1": exibir_cadastro(nome)
        elif opcao == "2": ver_notas(nome)
        elif opcao == "3": listar_professores_do_aluno(nome)
        elif opcao == "4": return
        else: print("Opção inválida.")
