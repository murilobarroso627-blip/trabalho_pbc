"""Funções relacionadas aos professores e notas."""
import def_alunos
import def_json

def cadastrar_professor():
    dados = def_json.carregar_dados()
    print("\n--- CADASTRO DE PROFESSOR ---")
    nome = input("Nome do professor: ").strip()
    if not nome:
        print("O nome não pode ficar vazio.")
        return
    if nome in dados["professores"]:
        print("Professor já cadastrado!")
        return
    dados["professores"][nome] = {
        "idade": input("Idade: ").strip(), "curso": input("Curso: ").strip(),
        "matricula": input("Matrícula: ").strip(), "materia": input("Matéria: ").strip(),
        "senha": def_json.gerar_hash(input("Senha: ")),
    }
    def_json.salvar_dados(dados)
    print("Professor cadastrado com sucesso!")

def listar_professores():
    professores = def_json.carregar_dados()["professores"]
    print("\n--- PROFESSORES CADASTRADOS ---")
    if not professores:
        print("Nenhum professor cadastrado.")
        return
    for nome, professor in professores.items():
        print("-------------------------")
        print(f"Nome: {nome}\nIdade: {professor.get('idade', '')}\nCurso: {professor.get('curso', '')}\nMatrícula: {professor.get('matricula', '')}\nMatéria: {professor.get('materia', '')}")

def buscar_professor(nome=None):
    nome = nome or input("Nome do professor: ").strip()
    professor = def_json.carregar_dados()["professores"].get(nome)
    if professor is None:
        print("Professor não encontrado.")
        return
    print("\n--- PROFESSOR ENCONTRADO ---")
    print(f"Nome: {nome}\nIdade: {professor.get('idade', '')}\nCurso: {professor.get('curso', '')}\nMatrícula: {professor.get('matricula', '')}\nMatéria: {professor.get('materia', '')}")

def adicionar_nota():
    dados = def_json.carregar_dados()
    nome = input("Nome do aluno: ").strip()
    aluno = dados["alunos"].get(nome)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    materia = input("Matéria: ").strip()
    if not materia:
        print("A matéria não pode ficar vazia.")
        return
    try: nota = float(input("Nota (0 a 10): "))
    except ValueError:
        print("Digite uma nota válida.")
        return
    if not 0 <= nota <= 10:
        print("A nota precisa estar entre 0 e 10.")
        return
    professor = input("Nome do professor responsável: ").strip()
    if professor not in dados["professores"]:
        print("Professor não encontrado.")
        return
    aluno.setdefault("notas", {})[materia] = {"nota": nota, "professor": professor}
    def_json.salvar_dados(dados)
    print("Nota registrada com sucesso!")

def editar_nota():
    dados = def_json.carregar_dados()
    aluno = dados["alunos"].get(input("Nome do aluno: ").strip())
    if aluno is None:
        print("Aluno não encontrado.")
        return
    materia = input("Matéria da nota: ").strip()
    notas = aluno.get("notas", {})
    if materia not in notas:
        print("Nota não encontrada.")
        return
    try: nova_nota = float(input("Nova nota: "))
    except ValueError:
        print("Nota inválida.")
        return
    if not 0 <= nova_nota <= 10:
        print("A nota deve estar entre 0 e 10.")
        return
    notas[materia]["nota"] = nova_nota
    def_json.salvar_dados(dados)
    print("Nota alterada!")

def menu_professor(nome):
    while True:
        print(f"\n===== ÁREA DO PROFESSOR =====\nProfessor: {nome}\n1 - Cadastrar aluno\n2 - Listar alunos\n3 - Buscar aluno\n4 - Adicionar nota\n5 - Editar nota\n6 - Ver meu cadastro\n7 - Listar outros professores\n8 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1": def_alunos.cadastrar_aluno()
        elif opcao == "2": def_alunos.listar_alunos()
        elif opcao == "3": def_alunos.buscar_aluno()
        elif opcao == "4": adicionar_nota()
        elif opcao == "5": editar_nota()
        elif opcao == "6": buscar_professor(nome)
        elif opcao == "7": listar_professores()
        elif opcao == "8": return
        else: print("Opção inválida.")
