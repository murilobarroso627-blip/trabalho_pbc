import def_adm as adm
import def_alunos as alunos
import def_json as json

def cadastrar_professor():
    dados = json.ler_json()
    print("\n--- CADASTRO DE PROFESSOR ---")
    matricula = input("Matrícula: ").strip()
    if matricula in dados["professores"]:
        print("Matrícula já cadastrada!")
        return
    nome_digitado = input("Nome do professor: ")
    nome = json.validar_strings(nome_digitado)
    while nome is None:
        print("Nome inválido. Use somente letras (incluindo acentos) e espaços.")
        nome_digitado = input("Nome do professor: ")
        nome = json.validar_strings(nome_digitado)
    idade = input("Idade: ").strip()
    curso_digitado = input("Curso: ").strip()
    curso = json.validar_strings(curso_digitado)
    while curso is None:
        print("Curso inválido. Use somente letras (incluindo acentos) e espaços.")
        curso_digitado = input("Curso: ").strip()
        curso = json.validar_strings(curso_digitado)
    materia_digitada = input("Matéria: ").strip()
    materia = json.validar_strings(materia_digitada)
    while materia is None:
        print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
        materia_digitada = input("Matéria: ").strip()
        materia = json.validar_strings(materia_digitada)
    senha = input("Senha: ")
    dados["professores"][matricula] = {
        "nome": nome, "idade": idade, "curso": curso, 
        "materia": materia, "senha": json.gerar_hash(senha)
    }
    json.atualizar_json(dados)
    print("Professor cadastrado com sucesso!")


def listar_professores():
    dados = json.ler_json()
    print("\n--- PROFESSORES CADASTRADOS ---")
    if not dados["professores"]:
        print("Nenhum professor cadastrado.")
        return
    for matricula, professor in dados["professores"].items():
        print("Matrícula:", matricula, "\nNome:", professor.get("nome", ""),
              "\nIdade:", professor.get("idade", ""),
              "\nCurso:", professor.get("curso", ""),
              "\nMatéria:", professor.get("materia", ""), "\n")

def buscar_professor():
    dados = json.ler_json()
    matricula = input("Matrícula do professor: ").strip()
    professor = dados["professores"].get(matricula)
    if professor is None:
        print("Professor não encontrado.")
        return
    mostrar_professor(matricula, professor)


def mostrar_professor(matricula, professor):
    print("\n--- PROFESSOR ENCONTRADO ---")
    print("Matrícula:", matricula, "\nNome:", professor.get("nome", ""),
          "\nIdade:", professor.get("idade", ""),
          "\nCurso:", professor.get("curso", ""),
          "\nMatrícula:", professor.get("matricula", ""),
          "\nMatéria:", professor.get("materia", ""))


def adicionar_nota():
    dados = json.ler_json()
    matricula = input("Matrícula do aluno: ").strip()
    aluno = dados["alunos"].get(matricula)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    materia_digitada = input("Matéria: ").strip()
    materia = json.validar_strings(materia_digitada)
    while materia is None:
        print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
        materia_digitada = input("Matéria: ").strip()
        materia = json.validar_strings(materia_digitada)
    nota = float(input("Nota (0 a 10): ").replace(",", "."))
    while not 0 <= nota <= 10:
        print("A nota precisa estar entre 0 e 10.")
        nota = float(input("Nota (0 a 10): ").replace(",", "."))
    professor = input("Matrícula do professor responsável: ").strip()
    if professor not in dados["professores"]:
        print("Professor não encontrado.")
        return
    aluno.setdefault("notas", {})[materia] = {"nota": nota, "professor": professor}
    json.atualizar_json(dados)
    print("Nota registrada com sucesso!")


def editar_nota():
    dados = json.ler_json()
    matricula = input("Matrícula do aluno: ").strip()
    aluno = dados["alunos"].get(matricula)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    materia_digitada = input("Matéria da nota: ").strip()
    materia = json.validar_strings(materia_digitada)
    while materia is None:
        print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
        materia_digitada = input("Matéria da nota: ").strip()
        materia = json.validar_strings(materia_digitada)
    notas = aluno.setdefault("notas", {})
    if materia not in notas:
        print("Nota não encontrada.")
        return
    try:
        nova_nota = float(input("Nova nota: ").replace(",", "."))
        if not 0 <= nova_nota <= 10:
            print("A nota deve estar entre 0 e 10.")
            return
    except ValueError:
        print("Nota inválida.")
        return
    notas[materia]["nota"] = nova_nota
    json.atualizar_json(dados)
    print("Nota alterada!")


def menu_professor(nome_professor):
    while True:
        dados = json.ler_json()
        if nome_professor not in dados["professores"]:
            print("Cadastro do professor não encontrado. Faça login novamente.")
            return
        print("\n===== ÁREA DO PROFESSOR =====")
        print("Professor:", nome_professor)
        print("1 - Cadastrar aluno\n2 - Listar alunos\n3 - Buscar aluno\n4 - Editar cadastro de aluno")
        print("5 - Adicionar nota\n6 - Editar nota\n7 - Ver cadastro de professor\n8 - Listar outros professores\n9 - Sair")
        opcao = int(input("Escolha: ").strip())
        match opcao:
            case 1:
                alunos.cadastrar_aluno()
            case 2:
                alunos.listar_alunos()
            case 3:
                alunos.buscar_aluno()
            case 4:
                adm.editar_cadastro("alunos")
            case 5:
                adicionar_nota()
            case 6:
                editar_nota()
            case 7:
                nome = input("Digite o nome do professor para ver o cadastro: ").strip()
                if nome in dados["professores"]:
                    mostrar_professor(nome, dados["professores"][nome])
                else:
                    print("Professor não encontrado.")
            case 8:
                listar_professores()
            case 9:
                break
            case _:
                print("Opção inválida.")
