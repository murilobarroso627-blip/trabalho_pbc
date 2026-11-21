import def_json
import def_alunos
import def_professor


def editar_cadastro(categoria):
    dados = def_json.ler_json()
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
    campos = {1: "nome", 2: "idade", 3: "curso", 4: "matricula", 6: "senha"}
    if categoria == "professores":
        campos[5] = "materia"
    campo = campos.get(opcao)
    if campo is None:
        print("Opção inválida.")
        return

    if campo == "nome":
        nome_digitado = input("Novo nome: ")
        novo_nome = def_json.validar_strings(nome_digitado)
        while novo_nome is None:
            print("Nome inválido. Use somente letras (incluindo acentos) e espaços.")
            nome_digitado = input("Novo nome: ")
            novo_nome = def_json.validar_strings(nome_digitado)
        if novo_nome != matricula:
            # Move o cadastro para a nova chave; não mantém a chave antiga.
            dados[categoria][novo_nome] = dados[categoria].pop(matricula)
    elif campo == "senha":
        cadastro["senha"] = def_json.gerar_hash(input("Nova senha: "))
    else:
        cadastro[campo] = input("Novo valor: ").strip()

    def_json.atualizar_json(dados)
    print("Cadastro atualizado com sucesso!")


def menu_admin():
    import def_alunos
    import def_professor
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====")
        print("1 - Cadastrar professor\n2 - Cadastrar aluno\n3 - Listar professores\n4 - Listar alunos")
        print("5 - Buscar professor\n6 - Buscar aluno\n7 - Editar professor\n8 - Editar aluno")
        print("9 - Adicionar nota\n10 - Editar nota\n11 - Ver notas de aluno\n12 - Reiniciar sistema\n13 - Sair")
        opcao = input("Escolha: ").strip()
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
            def_alunos.ver_notas(input("Nome do aluno: ").strip())
        elif opcao == "12":
            opcao = input("Tem certeza que deseja reiniciar o sistema? (s/n): ").lower()
            if opcao == "s": 
                def_json.reiniciar_json()
            print("Sistema reiniciado com sucesso!")
        elif opcao == "13": 
            break
        else: 
            print("Opção inválida.")
