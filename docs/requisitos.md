# Requisitos do Projeto Final - PBC

Este arquivo resume o enunciado do Projeto Final de PBC e serve como checklist de desenvolvimento e apresentação. A fonte é o documento entregue pela disciplina.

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

## Demonstração final

A apresentação deve mostrar: inicialização e leitura dos arquivos; login e permissões; cadastros; listagens; consultas; alterações; exclusões; validações; e fechamento/reabertura do sistema comprovando a persistência dos dados.

## Checklist deste repositório

| Requisito | Situação atual |
| --- | --- |
| Python, menus, funções e persistência em JSON | Implementado |
| Login com perfis e senhas em hash | Implementado |
| Cadastro, listagem, consulta e alteração | Implementado para alunos e professores |
| Consulta relacionada entre aluno, nota e professor | Implementado |
| Três entidades relacionadas e identificadores únicos validados | Pendente de aprimoramento |
| Exclusão de registros em duas entidades | Pendente |
| Tratamento de dependências ao excluir | Pendente |

> Antes da apresentação, confirme com a professora se as entidades escolhidas e o uso de hash de senha estão dentro do conteúdo trabalhado na disciplina.

**Data da apresentação final:** 07/12/2026.
