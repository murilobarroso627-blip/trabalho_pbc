import def_json as json


def cadastrar_aluno():
    dados = json.ler_json()
    print("\n--- CADASTRO DE ALUNO ---")
    matricula = input("Matrícula: ").strip()
    if matricula in dados["alunos"]:
            print("Matrícula já cadastrada!")
            return
    nome_digitado = input("Nome: ")
    nome = json.validar_strings(nome_digitado)
    while nome is None:
        print("Nome inválido. Use somente letras (incluindo acentos) e espaços.")
        nome_digitado = input("Nome: ")
        nome = json.validar_strings(nome_digitado)
    idade = input("Idade: ").strip()
    curso_digitado = input("Curso: ").strip()
    curso = json.validar_strings(curso_digitado)
    while curso is None:
        print("Curso inválido. Use somente letras (incluindo acentos) e espaços.")
        curso_digitado = input("Curso: ").strip()
        curso = json.validar_strings(curso_digitado)
    senha = input("Senha: ")
    dados["alunos"][matricula] = {
        "nome": nome, "idade": idade, "curso": curso,
        "senha": json.gerar_hash(senha), "notas": {}
    }
    json.atualizar_json(dados)
    print("Aluno cadastrado com sucesso!")

def listar_alunos():
    dados = json.ler_json()
    print("\n--- ALUNOS CADASTRADOS ---")
    if not dados["alunos"]:
        print("Nenhum aluno cadastrado.")
        return
    for matricula, aluno in dados["alunos"].items():
        print("Matrícula:", matricula, "\nNome:", aluno.get("nome", ""),
              "\nIdade:", aluno.get("idade", ""),
              "\nCurso:", aluno.get("curso", ""), "\n")


def buscar_aluno():
    dados = json.ler_json()
    matricula = input("Matrícula do aluno: ").strip()
    aluno = dados["alunos"].get(matricula)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    print("\n--- ALUNO ENCONTRADO ---")
    print("Nome:", aluno.get("nome", ""), "\nIdade:", aluno.get("idade", ""),
          "\nCurso:", aluno.get("curso", ""),
          "\nMatrícula:", matricula)


def ver_notas(matricula):
    dados = json.ler_json()
    aluno = dados["alunos"].get(matricula)
    if aluno is None:
        print("Aluno não encontrado.")
        return
    notas = aluno.setdefault("notas", {})
    print("\n--- NOTAS DO ALUNO ---")
    if not notas:
        print("Nenhuma nota cadastrada.")
        return
    for materia, info in notas.items():
        print("-------------------------")
        print("Matéria:", materia, "\nNota:", info.get("nota", ""),
              "\nProfessor:", info.get("professor", ""))



def menu_aluno(matricula):
    while True:
        dados = json.ler_json()
        aluno = dados["alunos"].get(matricula)
        if aluno is None:
            print("Este cadastro não existe mais. Faça login novamente.")
            return
        print("\n===== ÁREA DO ALUNO =====")
        print("Aluno:", aluno.get("nome"))
        print("1 - Ver meu cadastro\n2 - Ver minhas notas\n3 - Ver meus professores\n4 - Sair")
        opcao = int(input("Escolha: ").strip())
        match opcao:
            case 1:
                print("\n--- MEU CADASTRO ---")
                print("Nome:", aluno.get("nome"), "\nIdade:", aluno.get("idade", ""),
                      "\nCurso:", aluno.get("curso", ""),
                      "\nMatrícula:", aluno.get("matricula", ""))
            case 2:
                ver_notas(matricula)
            case 3:
                notas = aluno.get("notas", {})
                if not notas:
                    print("Nenhum professor vinculado às suas matérias.")
                else:
                    for materia, info in notas.items():
                        print("Matéria:", materia, "\nProfessor:", info.get("professor", "Não informado"))
            case 4:
                break
            case _:
                print("Opção inválida.")


