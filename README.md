# Sistema Escolar

Sistema de gerenciamento escolar em Python, executado no terminal. Permite cadastrar alunos e professores, registrar notas e consultar informações de acordo com o perfil de cada usuário. Foi desenvolvido como projeto final da disciplina de PBC (Programação Básica de Computadores), usando apenas a biblioteca padrão do Python.

## Funcionalidades

- **Login por perfil:** administrador, professor e aluno, cada um com um menu e permissões próprios.
- **Cadastro, listagem, busca, edição e exclusão** de alunos e professores.
- **Notas:** registro e edição de notas por aluno e matéria, vinculadas a um professor.
- **Consultas relacionadas:** o aluno vê suas notas e os professores das suas matérias.
- **Validação de entradas:** nomes, cursos e matérias aceitam somente letras (com acentos) e espaços; notas precisam estar entre 0 e 10; opções de menu inválidas não fecham o programa.
- **Persistência em JSON:** os dados são gravados em `dados.json` a cada alteração e continuam disponíveis depois de fechar e reabrir o programa.
- **Senhas protegidas:** as senhas são guardadas como hash SHA-256, nunca em texto puro.

## Perfis e permissões

| Perfil | O que pode fazer |
| --- | --- |
| Administrador | Cadastrar, listar, buscar, editar e excluir alunos e professores; adicionar e editar notas; ver notas de qualquer aluno; reiniciar o sistema. |
| Professor | Cadastrar, listar, buscar e editar alunos; adicionar e editar notas; ver cadastros de professores. |
| Aluno | Ver o próprio cadastro, as próprias notas e os professores das suas matérias. |

## Requisitos

- [Python 3.10 ou superior](https://www.python.org/downloads/) (o projeto usa `match/case`).
- Nenhuma biblioteca externa.

## Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/murilobarroso627-blip/trabalho_pbc.git
   cd trabalho_pbc
   ```

2. Execute o programa **de dentro da pasta do projeto**:

   ```bash
   python trabalho.py
   ```

   Em alguns sistemas o comando é `python3 trabalho.py`.

## Primeiro acesso

Na primeira execução, o arquivo `dados.json` é criado automaticamente com um administrador padrão. Escolha a opção **1 - Administrador** e entre com:

| Matrícula | Senha |
| --- | --- |
| `admin` | `1234` |

Em seguida, cadastre professores e alunos pelo menu do administrador. Cada cadastro é identificado pela **matrícula**, que não pode se repetir dentro da mesma categoria.

> A senha padrão do administrador não pode ser alterada pelo programa. Se for usar o sistema fora de um contexto de estudo, altere o hash em `def_json.py` (função `dados_iniciais`).

## Estrutura do projeto

```text
trabalho.py          # ponto de entrada: menu principal e login
def_json.py          # leitura, gravação, validação, hash e login
def_adm.py           # menu e funções do administrador (editar e excluir cadastros)
def_alunos.py        # cadastro, consultas e menu do aluno
def_professor.py     # cadastro de professores, notas e menu do professor
dados.example.json   # exemplo da estrutura inicial dos dados
docs/                # documentação do trabalho
```

## Estrutura dos dados

Os dados ficam em um único arquivo, `dados.json`, organizado por categoria. A chave de cada registro é a matrícula:

```json
{
    "alunos": {
        "2024001": {
            "nome": "Maria Silva",
            "idade": "17",
            "curso": "Informática",
            "senha": "<hash sha-256>",
            "notas": {
                "Matemática": {"nota": 8.5, "professor": "P100"}
            }
        }
    },
    "professores": {
        "P100": {
            "nome": "João Souza",
            "idade": "40",
            "curso": "Matemática",
            "materia": "Matemática",
            "senha": "<hash sha-256>"
        }
    },
    "administradores": {
        "admin": {"senha": "<hash sha-256>"}
    }
}
```

A nota de um aluno guarda a matrícula do professor responsável, e é por essa referência que o sistema consulta dados de professores e alunos em conjunto.

O `dados.json` não é enviado ao GitHub, porque pode conter cadastros locais. Use o `dados.example.json` apenas como referência.

## Autores

Projeto desenvolvido em grupo para a disciplina de PBC:

- [Murilo](https://github.com/murilobarroso627-blip)
- Matheus.
- Lucca.

## Limitações conhecidas

- As notas ficam dentro do registro do aluno, sem identificador próprio.
- Excluir um professor que ainda tem notas vinculadas deixa essas notas apontando para uma matrícula inexistente.
- As notas exibem a matrícula do professor, e não o nome.
- O hash SHA-256 é simples e sem salt, suficiente para fins didáticos, mas não recomendado para produção.
- Se o `dados.json` estiver corrompido, o programa o recria do zero e os cadastros anteriores são perdidos.

## Ideias para evoluir

- Criar uma entidade de disciplinas, com identificador, e ligar as notas a ela.
- Impedir a exclusão de professores com notas vinculadas, ou reatribuir as notas antes de excluir.
- Exibir o nome do professor nas consultas de notas.
- Permitir a troca da senha do administrador.
- Usar hash com salt (por exemplo, `hashlib.pbkdf2_hmac`).
