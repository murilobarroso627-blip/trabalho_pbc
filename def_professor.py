import def_json
import def_alunos


def cadastrar_professor():
    dados = def_json.ler_json()
    print("\n--- CADASTRO DE PROFESSOR ---")
    matricula = input("Matrícula: ").strip()
    if matricula in dados["professores"]:
        print("Matrícula já cadastrada!")
        return
    nome_digitado = input("Nome do professor: ")
    nome = def_json.validar_strings(nome_digitado)
    while nome is None:
        print("Nome inválido. Use somente letras (incluindo acentos) e espaços.")
        nome_digitado = input("Nome do professor: ")
        nome = def_json.validar_strings(nome_digitado)
    idade = input("Idade: ").strip()
    curso_digitado = input("Curso: ").strip()
    curso = def_json.validar_strings(curso_digitado)
    while curso is None:
        print("Curso inválido. Use somente letras (incluindo acentos) e espaços.")
        curso_digitado = input("Curso: ").strip()
        curso = def_json.validar_strings(curso_digitado)
    materia_digitada = input("Matéria: ").strip()
    materia = def_json.validar_strings(materia_digitada)
    while materia is None:
        print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
        materia_digitada = input("Matéria: ").strip()
        materia = def_json.validar_strings(materia_digitada)
    senha = input("Senha: ")
    dados["professores"][matricula] = {
        "nome": nome, "idade": idade, "curso": curso, 
        "materia": materia, "senha": def_json.gerar_hash(senha)
    }
    def_json.atualizar_json(dados)
    print("Professor cadastrado com sucesso!")


def listar_professores():
    dados = def_json.ler_json()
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
    dados = def_json.ler_json()
    matricula = input("Matrícula do professor: ").strip()
    professor = dados["professores"].get(matricula)
    if professor is None:
        print("Professor não encontrado.")
        return
    _mostrar_professor(matricula, professor)


def _mostrar_professor(matricula, professor):
    print("\n--- PROFESSOR ENCONTRADO ---")
    print("Matrícula:", matricula, "\nNome:", professor.get("nome", ""),
          "\nIdade:", professor.get("idade", ""),
          "\nCurso:", professor.get("curso", ""),
          "\nMatrícula:", professor.get("matricula", ""),
          "\nMatéria:", professor.get("materia", ""))


def adicionar_nota():
    dados = def_json.ler_json()
    matricula = input("Matrícula do aluno: ").strip()
    aluno = dados["alunos"].get(matricula)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    materia_digitada = input("Matéria: ").strip()
    materia = def_json.validar_strings(materia_digitada)
    while materia is None:
        print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
        materia_digitada = input("Matéria: ").strip()
        materia = def_json.validar_strings(materia_digitada)
    nota = float(input("Nota (0 a 10): ").replace(",", "."))
    while not 0 <= nota <= 10:
        print("A nota precisa estar entre 0 e 10.")
        nota = float(input("Nota (0 a 10): ").replace(",", "."))
    professor = input("Matrícula do professor responsável: ").strip()
    if professor not in dados["professores"]:
        print("Professor não encontrado.")
        return
    aluno.setdefault("notas", {})[materia] = {"nota": nota, "professor": professor}
    def_json.atualizar_json(dados)
    print("Nota registrada com sucesso!")


def editar_nota():
    dados = def_json.ler_json()
    matricula = input("Matrícula do aluno: ").strip()
    aluno = dados["alunos"].get(matricula)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    materia_digitada = input("Matéria da nota: ").strip()
    materia = def_json.validar_strings(materia_digitada)
    while materia is None:
        print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
        materia_digitada = input("Matéria da nota: ").strip()
        materia = def_json.validar_strings(materia_digitada)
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
    def_json.atualizar_json(dados)
    print("Nota alterada!")


def menu_professor(nome_professor):
    import def_adm
    import def_alunos
    while True:
        dados = def_json.ler_json()
        if nome_professor not in dados["professores"]:
            print("Cadastro do professor não encontrado. Faça login novamente.")
            return
        print("\n===== ÁREA DO PROFESSOR =====")
        print("Professor:", nome_professor)
        print("1 - Cadastrar aluno\n2 - Listar alunos\n3 - Buscar aluno\n4 - Editar cadastro de aluno")
        print("5 - Adicionar nota\n6 - Editar nota\n7 - Ver cadastro de professor\n8 - Listar outros professores\n9 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1": def_alunos.cadastrar_aluno()
        elif opcao == "2": def_alunos.listar_alunos()
        elif opcao == "3": def_alunos.buscar_aluno()
        elif opcao == "4": def_adm.editar_cadastro("alunos")
        elif opcao == "5": adicionar_nota()
        elif opcao == "6": editar_nota()
        elif opcao == "7": _mostrar_professor(nome_professor, dados["professores"][nome_professor])
        elif opcao == "8": listar_professores()
        elif opcao == "9": break
        else: print("Opção inválida.")
