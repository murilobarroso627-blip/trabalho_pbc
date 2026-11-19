# Sistema Escolar

Projeto em Python para cadastrar alunos e professores, registrar notas e consultar informações de cada perfil.

## Funcionalidades

- Login para administrador, professor e aluno.
- Cadastro, listagem, busca e edição de alunos e professores.
- Registro e edição de notas.
- Consulta de notas e professores vinculados a um aluno.
- Dados persistidos localmente em `dados.json`.

## Requisitos do trabalho

O resumo dos requisitos oficiais, o checklist de atendimento e os pontos pendentes estão em [docs/requisitos.md](docs/requisitos.md).

## Como executar

1. Instale o [Python 3](https://www.python.org/downloads/).
2. Clone este repositório.
3. No terminal, entre na pasta do projeto e execute:

```bash
python trabalho.py
```

Não são necessárias bibliotecas externas.

## Primeiro acesso

Na primeira execução, `dados.json` será criado automaticamente. Use as credenciais abaixo para entrar como administrador:

| Usuário | Senha |
| --- | --- |
| `admin` | `1234` |

Depois, altere a senha padrão pelo menu de edição de cadastro.

## Estrutura

```text
trabalho.py        # ponto de entrada do programa
def_json.py        # leitura, gravação e autenticação
def_adm.py         # recursos do administrador
def_alunos.py      # recursos dos alunos
def_professor.py   # recursos dos professores
dados.example.json # exemplo da estrutura dos dados
docs/requisitos.md # resumo do enunciado e checklist
```

`dados.json` não é enviado ao GitHub: ele pode conter cadastros locais. O arquivo `dados.example.json` serve somente como referência.
