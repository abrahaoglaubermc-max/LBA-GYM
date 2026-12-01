# LBA GYM — Sistema de Gestão de Academia

Projeto acadêmico desenvolvido em Python para a disciplina Coding (ADS).

## 1. Objetivo

O LBA GYM é um sistema de gerenciamento executado exclusivamente pelo terminal. Seu objetivo é organizar os cadastros de alunos e planos de uma academia, permitindo consultar, alterar e excluir registros, além de visualizar indicadores simples.

## 2. Funcionalidades

### Gestão de alunos
- Cadastrar aluno com nome, CPF, idade, e-mail, telefone e plano (ou sem plano inicial, ativando posteriormente).
- Consultar por matrícula, nome ou CPF.
- Listar alunos cadastrados.
- Alterar nome, idade, e-mail e telefone.
- Excluir aluno mediante confirmação.
- Ativar ou inativar uma matrícula.
- Ativar ou trocar o plano de um aluno já cadastrado pelo menu de gestão de alunos.
- Impedir CPF duplicado.

### Gestão de planos
- Cadastrar plano com nome, preço e duração.
- Consultar plano por ID ou nome.
- Listar planos.
- Alterar dados do plano.
- Excluir plano quando não houver alunos vinculados.
- Ativar ou inativar um plano.
- Impedir nomes de planos duplicados.

### Relatórios
- Painel com quantidade de alunos ativos e inativos e planos cadastrados.
- Estimativa de receita mensal potencial, calculada com base nos alunos ativos e nos preços dos planos.
- Quantidade de alunos ativos por plano.

## 3. Regras de negócio e validações

1. O CPF deve conter 11 números e não pode estar cadastrado para outro aluno.
2. O e-mail precisa apresentar um formato básico válido.
3. A idade permitida no cadastro é de 14 a 110 anos.
4. O preço de um plano deve ser maior que zero.
5. A duração do plano deve estar entre 1 e 365 dias.
6. Um aluno só pode ser vinculado a um plano ativo.
7. Não é permitido cadastrar dois planos com o mesmo nome.
8. Um plano vinculado a alunos não pode ser excluído.
9. Exclusões de alunos e planos exigem confirmação.

## 4. Tecnologias e armazenamento

- Linguagem: Python 3.
- Interface: terminal, com `input()` e `print()`.
- Armazenamento: listas e dicionários Python em memória.
- Não utiliza banco de dados, arquivos de dados, interface gráfica ou frameworks web.

**Importante:** os registros são temporários. Ao encerrar o programa, os dados cadastrados são perdidos, conforme a orientação do projeto avaliativo.

## 5. Organização do projeto

```text
LBA_GYM_SISTEMA/
│
├── main.py
├── README.md
├── PROMPTS_IA.md
└── lba_gym/
    ├── __init__.py
    ├── dados.py
    ├── validacoes.py
    ├── alunos.py
    ├── planos.py
    ├── relatorios.py
    └── menu.py
```

## 6. Como executar

1. Instale o Python 3, caso ainda não esteja instalado.
2. Extraia a pasta do projeto.
3. Abra a pasta `LBA_GYM_SISTEMA` no VS Code.
4. Abra o terminal integrado e execute:

```bash
python main.py
```
 