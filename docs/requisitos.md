# Requisitos do Projeto Final - PBC

Este arquivo resume o enunciado do Projeto Final de PBC e mostra como o Sistema Escolar atende a cada requisito. A fonte é o documento entregue pela disciplina.

## Objetivo

Desenvolver um sistema de gerenciamento em Python com programação estruturada. O sistema precisa cadastrar, consultar, alterar e excluir informações, mantendo os dados em arquivos mesmo após fechar o programa.

## Requisitos principais

- Interface textual organizada, com menus e mensagens claras.
- Código dividido em funções.
- Uso de condicionais, repetições, listas e dicionários.
- Leitura e gravação reais de arquivos.
- Validação de entradas e tratamento de erros.
- Dados consistentes: sem duplicidades indevidas ou referências inválidas.
- Pelo menos três entidades relacionadas, cada uma com atributos e identificador único.
- Login armazenado em arquivo, com pelo menos os perfis Administrador e Usuário comum.
- Senhas não armazenadas em texto puro.
- Encerramento de sessão e bloqueio de funções protegidas antes do login.

## Funcionalidades obrigatórias

- Cadastro em pelo menos duas entidades.
- Listagem de pelo menos duas entidades.
- Consulta de um registro por identificador.
- Consulta usando dados de entidades relacionadas.
- Alteração de registros de pelo menos duas entidades.
- Exclusão em pelo menos duas entidades, preservando a consistência dos relacionamentos.
- Menu principal com saída correta.

## Demonstração prevista no enunciado

A apresentação deve mostrar: inicialização e leitura dos arquivos; login e permissões; cadastros; listagens; consultas; alterações; exclusões; validações; e fechamento/reabertura do sistema comprovando a persistência dos dados.

## Como o projeto atende aos requisitos

| Requisito | Situação | Observações |
| --- | --- | --- |
| Python, menus, funções e persistência em JSON | ✅ Atendido | Dados em `dados.json`, criado automaticamente na primeira execução. |
| Login com perfis e senhas em hash | ✅ Atendido | Administrador, professor e aluno, com senhas em SHA-256. |
| Bloqueio de funções antes do login e encerramento de sessão | ✅ Atendido | Os menus só abrem após o login, e cada um tem a opção de sair. |
| Cadastro, listagem, consulta por identificador e alteração | ✅ Atendido | Alunos e professores, identificados pela matrícula (única por categoria). |
| Consulta relacionada entre aluno, nota e professor | ✅ Atendido | O aluno vê suas notas e os professores das matérias. |
| Validação de entradas | ✅ Atendido | Nomes, cursos e matérias só com letras e espaços, notas de 0 a 10 e opções de menu inválidas tratadas. |
| Exclusão em duas entidades | ⚠️ Parcial | Alunos e professores podem ser excluídos, mas excluir um professor com notas vinculadas deixa referências inválidas. |
| Três entidades relacionadas com identificador único | ⚠️ Parcial | Alunos e professores têm matrícula; as notas ficam dentro do registro do aluno, sem identificador próprio. |

## Pontos de melhoria

- Impedir a exclusão de um professor que ainda tem notas vinculadas, ou reatribuir as notas antes de excluir.
- Transformar as notas (ou as disciplinas) em uma entidade própria, com identificador.
- Exibir o nome do professor nas consultas de notas, em vez da matrícula.
- Validar a idade como número e rejeitar matrícula e senha vazias.
- Permitir a troca da senha do administrador.
