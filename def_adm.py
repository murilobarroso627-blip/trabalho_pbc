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

    print("\n1 - Alterar nome\n2 - Alterar idade\n3 - Alterar curso\n")
    if categoria == "professores":
        print("4 - Alterar matéria")
    print("5 - Alterar senha")
    opcao = json.ler_opcao("Escolha uma opção: ")
    match opcao:
        case 1:    
            nome_digitado = input("Novo nome: ")
            novo_nome = json.validar_strings(nome_digitado)
            while novo_nome is None:
                print("Nome inválido. Use somente letras (incluindo acentos) e espaços.")
                nome_digitado = input("Novo nome: ")
                novo_nome = json.validar_strings(nome_digitado)
            cadastro["nome"] = novo_nome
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
            if categoria != "professores":
                print("Opção inválida.")
                return
            if categoria == "professores":
                materia_digitada = input("Nova matéria: ").strip()
                nova_materia = json.validar_strings(materia_digitada)
                while nova_materia is None:
                    print("Matéria inválida. Use somente letras (incluindo acentos) e espaços.")
                    materia_digitada = input("Nova matéria: ").strip()
                    nova_materia = json.validar_strings(materia_digitada)
                cadastro["materia"] = nova_materia
        case 5:
            nova_senha = input("Nova senha: ")
            cadastro["senha"] = json.gerar_hash(nova_senha)
        case _:
            print("Opção inválida.")
            return
    json.atualizar_json(dados)
    print("Cadastro atualizado com sucesso!")

def excluir_cadastro(categoria):
    matricula = input(f"Matrícula do {categoria} a ser excluído: ").strip()
    dados = json.ler_json()
    if matricula in dados[categoria]:
        del dados[categoria][matricula]
        json.atualizar_json(dados)
        print(f"{categoria.capitalize()} excluído com sucesso!")
    else:
        print(f"{categoria.capitalize()} não encontrado.")


def menu_admin():
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====")
        print("Qual area deseja acessar?")
        print("1 - Professores\n2 - Alunos")
        opcao1 = json.ler_opcao("Escolha uma opção: ")
        while opcao1 not in [1, 2]:
            print("Opção inválida. Escolha 1 ou 2.")
            opcao1 = json.ler_opcao("Escolha uma opção: ")
        while opcao1 == 1:
            print("1 - Cadastrar professor\n2 - Listar professores\n3 - Buscar professor\n4 - Editar professor\n5 - Adicionar nota\n6 - Editar nota\n7 - Ver notas de professor\n8 - Excluir professor\n 9 - Reiniciar sistema\n10 - Sair")
            opcao2 = json.ler_opcao("Escolha uma opção: ")
            match opcao2:
                case 1:
                    professores.cadastrar_professor()
                case 2:
                    professores.listar_professores()
                case 3:
                    professores.buscar_professor()
                case 4:
                    editar_cadastro("professores")
                case 5:
                    professores.adicionar_nota()
                case 6:
                    professores.editar_nota()
                case 7:
                    matricula = input("Matrícula do professor: ").strip()
                    professores.ver_notas(matricula)
                case 8:
                    excluir_cadastro("professores")
                case 9:
                    opcao = input("Tem certeza que deseja reiniciar o sistema? (s/n): ").lower()
                    if opcao == "s": 
                        json.reiniciar_json()
                        print("Sistema reiniciado com sucesso!")
                    else: 
                        print("Operação cancelada.")
                case 10:
                    break
                case _:
                    print("Opção inválida.")
        while opcao1 == 2:
            print("1 - Cadastrar aluno\n2 - Listar alunos\n3 - Buscar aluno\n4 - Editar aluno\n5 - Adicionar nota\n6 - Editar nota\n7 - Ver notas de aluno\n8 - Excluir aluno")
            opcao2 = json.ler_opcao("Escolha uma opção: ")
            match opcao2:
                case 1:
                    alunos.cadastrar_aluno()
                case 2:
                    alunos.listar_alunos()
                case 3:
                    alunos.buscar_aluno()
                case 4:
                    editar_cadastro("alunos")
                case 5:
                    professores.adicionar_nota()
                case 6:
                    professores.editar_nota()
                case 7:
                    matricula = input("Matrícula do aluno: ").strip()
                    alunos.ver_notas(matricula)
                case 8:
                    excluir_cadastro("alunos")
                case _:
                    print("Opção inválida.")
