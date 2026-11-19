"""Funções disponíveis para administradores."""
import def_alunos
import def_json
import def_professor

def editar_cadastro(categoria):
    dados = def_json.carregar_dados()
    nome = input("Nome atual: ").strip()
    cadastro = dados.get(categoria, {}).get(nome)
    if cadastro is None:
        print("Cadastro não encontrado.")
        return
    campos = {"1": "nome", "2": "idade", "3": "curso", "4": "matricula", "5": "materia", "6": "senha"}
    opcoes = ["1", "2", "3", "4", "6"]
    if categoria == "professores": opcoes.insert(4, "5")
    rotulos = {"1": "Alterar nome", "2": "Alterar idade", "3": "Alterar curso", "4": "Alterar matrícula", "5": "Alterar matéria", "6": "Alterar senha"}
    for opcao in opcoes: print(f"{opcao} - {rotulos[opcao]}")
    opcao = input("Escolha: ").strip()
    if opcao not in opcoes:
        print("Opção inválida.")
        return
    campo = campos[opcao]
    if campo == "nome":
        novo_nome = input("Novo nome: ").strip()
        if not novo_nome:
            print("O nome não pode ficar vazio.")
            return
        if novo_nome in dados[categoria]:
            print("Já existe um cadastro com esse nome.")
            return
        dados[categoria][novo_nome] = dados[categoria].pop(nome)
        if categoria == "professores":
            for aluno in dados["alunos"].values():
                for nota in aluno.get("notas", {}).values():
                    if nota.get("professor") == nome: nota["professor"] = novo_nome
    elif campo == "senha":
        cadastro["senha"] = def_json.gerar_hash(input("Nova senha: "))
    else:
        cadastro[campo] = input("Novo valor: ").strip()
    def_json.salvar_dados(dados)
    print("Cadastro atualizado!")

def menu_admin():
    while True:
        print("\n===== ÁREA DO ADMINISTRADOR =====\n1 - Cadastrar professor\n2 - Cadastrar aluno\n3 - Listar professores\n4 - Listar alunos\n5 - Buscar professor\n6 - Buscar aluno\n7 - Editar professor\n8 - Editar aluno\n9 - Adicionar nota\n10 - Editar nota\n11 - Ver notas de aluno\n12 - Reiniciar sistema\n13 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1": def_professor.cadastrar_professor()
        elif opcao == "2": def_alunos.cadastrar_aluno()
        elif opcao == "3": def_professor.listar_professores()
        elif opcao == "4": def_alunos.listar_alunos()
        elif opcao == "5": def_professor.buscar_professor()
        elif opcao == "6": def_alunos.buscar_aluno()
        elif opcao == "7": editar_cadastro("professores")
        elif opcao == "8": editar_cadastro("alunos")
        elif opcao == "9": def_professor.adicionar_nota()
        elif opcao == "10": def_professor.editar_nota()
        elif opcao == "11": def_alunos.ver_notas(input("Nome do aluno: ").strip())
        elif opcao == "12":
            if input("Isso apagará os cadastros. Continuar? (s/n): ").lower() == "s":
                def_json.reiniciar_dados()
                print("Sistema reiniciado!")
            else: print("Operação cancelada.")
        elif opcao == "13": return
        else: print("Opção inválida.")
