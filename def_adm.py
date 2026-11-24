import def_json as json
import def_alunos as alunos
import def_professor as professores


def editar_cadastro(categoria):
    dados = json.ler_json()
    matricula = input("Matrícula atual: ").strip()
    cadastro = dados[categoria].get(matricula)
    if cadastro is None:
        print("Cadastro não encontrado.")
        return

    print("\n1 - Alterar nome\n2 - Alterar idade\n3 - Alterar curso\n4 - Alterar matrícula")
    if categoria == "professores":
        print("5 - Alterar matéria")
    print("6 - Alterar senha")
    opcao = int(input("Escolha: ").strip())
    match opcao:
        case 1:    
            nome_digitado = input("Novo nome: ")
            novo_nome = json.validar_strings(nome_digitado)
            while novo_nome is None:
                print("Nome inválido. Use somente letras (incluindo acentos) e espaços.")
                nome_digitado = input("Novo nome: ")
                novo_nome = json.validar_strings(nome_digitado)
        case 2:
            cadastro["idade"] = input("Nova idade: ").strip()
        case 3:
            curso_digitado = input("Novo curso: ").strip()
            novo_curso = json.validar_strings(curso_digitado)
            while novo_curso is None:
                print("Curso inválido. Use somente letras (incluindo acentos) e espaços.")
                curso_digitado = input("Novo curso: ").strip()
                novo_curso = json.validar_strings(curso_digitado)
            cadastro["curso"] = novo_curso
        case 4:
            nova_matricula = input("Nova matrícula: ").strip()
            if nova_matricula != matricula:
                # Move o cadastro para a nova chave; não mantém a chave antiga.
                dados[categoria][nova_matricula] = dados[categoria].pop(matricula)
        case 5:
            if categoria == "professores":
                materia_digitada = input("Nova matéria: ").strip()
                nova_materia = json.validar_strings(materia_digitada)
                while nova_materia is None:
                    print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
                    materia_digitada = input("Nova matéria: ").strip()
                    nova_materia = json.validar_strings(materia_digitada)
                cadastro["materia"] = nova_materia
        case 6:
            senha_digitada = input("Nova senha: ")
            nova_senha = json.validar_strings(senha_digitada)
            while nova_senha is None:
                print("Senha inválida. Use somente letras (incluindo acentos) e espaços.")
                senha_digitada = input("Nova senha: ")
                nova_senha = json.validar_strings(senha_digitada)
            cadastro["senha"] = json.gerar_hash(nova_senha)
    json.atualizar_json(dados)
    print("Cadastro atualizado com sucesso!")


def menu_admin():
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====")
        print("1 - Cadastrar professor\n2 - Cadastrar aluno\n3 - Listar professores\n4 - Listar alunos")
        print("5 - Buscar professor\n6 - Buscar aluno\n7 - Editar professor\n8 - Editar aluno")
        print("9 - Adicionar nota\n10 - Editar nota\n11 - Ver notas de aluno\n12 - Reiniciar sistema\n13 - Sair")
        opcao = int(input("Escolha: ").strip())
        match opcao:
            case 1:
                professores.cadastrar_professor()
            case 2:
                alunos.cadastrar_aluno()
            case 3:
                professores.listar_professores()
            case 4:
                alunos.listar_alunos()
            case 5:
                professores.buscar_professor()
            case 6:
                alunos.buscar_aluno()
            case 7:
                editar_cadastro("professores")
            case 8:
                editar_cadastro("alunos")
            case 9:
                professores.adicionar_nota()
            case 10:
                professores.editar_nota()
            case 11:
                matricula = input("Matrícula do aluno: ").strip()
                alunos.ver_notas(matricula)
            case 12:
                opcao = input("Tem certeza que deseja reiniciar o sistema? (s/n): ").lower()
                if opcao == "s": 
                    json.reiniciar_json()
                print("Sistema reiniciado com sucesso!")
            case 13: 
                break
            case _: 
                print("Opção inválida.")
