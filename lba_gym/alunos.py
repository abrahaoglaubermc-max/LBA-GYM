from . import dados
from .validacoes import (
    ler_texto, ler_inteiro, ler_email, ler_cpf, confirmar, pausar
)


def localizar_aluno_por_id(aluno_id):
    for aluno in dados.alunos:
        if aluno["id"] == aluno_id:
            return aluno
    return None


def listar_alunos():
    print("\n" + "=" * 76)
    print("                         ALUNOS CADASTRADOS")
    print("=" * 76)
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
    else:
        print(f"{'ID':<5} {'NOME':<25} {'CPF':<15} {'PLANO':<15} {'STATUS':<10}")
        print("-" * 76)
        for aluno in dados.alunos:
            plano = proximo_nome_plano(aluno["plano_id"])
            print(
                f"{aluno['id']:<5} {aluno['nome'][:24]:<25} "
                f"{aluno['cpf']:<15} {plano[:14]:<15} {aluno['status']:<10}"
            )
    print("=" * 76)
    pausar()


def proximo_nome_plano(plano_id):
    for plano in dados.planos:
        if plano["id"] == plano_id:
            return plano["nome"]
    return "Sem plano"


def cadastrar_aluno():
    print("\n--- CADASTRO DE ALUNO ---")
    nome = ler_texto("Nome completo: ")
    cpf = ler_cpf()
    if any(a["cpf"] == cpf for a in dados.alunos):
        print("Já existe um aluno cadastrado com esse CPF.")
        pausar()
        return

    idade = ler_inteiro("Idade: ", 14, 110)
    email = ler_email()
    telefone = ler_texto("Telefone: ")

    planos_ativos = [p for p in dados.planos if p["ativo"]]
    plano_id = None
    status = "Inativo"

    if planos_ativos:
        print("\nPlanos disponíveis:")
        for plano in planos_ativos:
            print(
                f"{plano['id']} - {plano['nome']} | "
                f"R$ {plano['preco']:.2f} | {plano['duracao']} dias"
            )

        if confirmar("Deseja vincular e ativar um plano agora?"):
            while True:
                id_informado = ler_inteiro("ID do plano: ", 1)
                plano = next((p for p in planos_ativos if p["id"] == id_informado), None)
                if plano:
                    plano_id = plano["id"]
                    status = "Ativo"
                    break
                print("Plano não encontrado ou inativo. Escolha um ID da lista.")
        else:
            print("Aluno cadastrado sem plano ativo. Poderá ativar depois na opção 7.")
    else:
        print(
            "\nNenhum plano ativo no momento. "
            "O aluno ficará como 'Inativo' e poderá ter o plano ativado depois na opção 7."
        )

    aluno = {
        "id": dados.proximo_id_aluno,
        "nome": nome,
        "cpf": cpf,
        "idade": idade,
        "email": email,
        "telefone": telefone,
        "plano_id": plano_id,
        "status": status
    }
    dados.alunos.append(aluno)
    dados.proximo_id_aluno += 1
    print(f"\nAluno {nome} cadastrado com sucesso! Matrícula: {aluno['id']}.")
    pausar()


def consultar_aluno():
    print("\n--- CONSULTAR ALUNO ---")
    termo = ler_texto("Digite o ID, nome ou CPF: ").strip().lower()
    termo_numeros = "".join(ch for ch in termo if ch.isdigit())
    encontrados = []
    for a in dados.alunos:
        cpf_numeros = "".join(ch for ch in str(a["cpf"]) if ch.isdigit())
        bate_id = termo == str(a["id"])
        bate_nome = termo in str(a["nome"]).lower()
        bate_cpf = (termo in str(a["cpf"]).lower()) or (
            bool(termo_numeros) and termo_numeros in cpf_numeros
        )
        if bate_id or bate_nome or bate_cpf:
            encontrados.append(a)

    if not encontrados:
        print("Nenhum aluno encontrado.")
    else:
        for aluno in encontrados:
            print("-" * 45)
            print(f"Matrícula: {aluno['id']}")
            print(f"Nome: {aluno['nome']}")
            print(f"CPF: {aluno['cpf']}")
            print(f"Idade: {aluno['idade']} anos")
            print(f"E-mail: {aluno['email']}")
            print(f"Telefone: {aluno['telefone']}")
            print(f"Plano: {proximo_nome_plano(aluno['plano_id'])}")
            print(f"Status: {aluno['status']}")
    pausar()


def alterar_aluno():
    print("\n--- ALTERAR DADOS DO ALUNO ---")
    aluno_id = ler_inteiro("ID da matrícula: ", 1)
    aluno = localizar_aluno_por_id(aluno_id)
    if not aluno:
        print("Aluno não encontrado.")
        pausar()
        return

    print(f"Editando: {aluno['nome']}")
    print("Deixe o campo vazio para manter o valor atual.")
    novo_nome = input(f"Nome [{aluno['nome']}]: ").strip()
    if novo_nome:
        aluno["nome"] = novo_nome

    nova_idade = input(f"Idade [{aluno['idade']}]: ").strip()
    if nova_idade:
        try:
            idade = int(nova_idade)
            if 14 <= idade <= 110:
                aluno["idade"] = idade
            else:
                print("Idade fora do intervalo permitido. Valor mantido.")
        except ValueError:
            print("Idade inválida. Valor mantido.")

    novo_email = input(f"E-mail [{aluno['email']}]: ").strip().lower()
    if novo_email:
        if "@" in novo_email and "." in novo_email.split("@")[-1]:
            aluno["email"] = novo_email
        else:
            print("E-mail inválido. Valor anterior mantido.")

    novo_telefone = input(f"Telefone [{aluno['telefone']}]: ").strip()
    if novo_telefone:
        aluno["telefone"] = novo_telefone

    print("Dados do aluno atualizados.")
    pausar()


def excluir_aluno():
    print("\n--- EXCLUIR ALUNO ---")
    aluno_id = ler_inteiro("ID da matrícula: ", 1)
    aluno = localizar_aluno_por_id(aluno_id)
    if not aluno:
        print("Aluno não encontrado.")
    elif confirmar(f"Confirma a exclusão de {aluno['nome']}?"):
        dados.alunos.remove(aluno)
        print("Aluno excluído com sucesso.")
    else:
        print("Operação cancelada.")
    pausar()


def alterar_status_aluno():
    print("\n--- ATIVAR / INATIVAR ALUNO ---")
    aluno_id = ler_inteiro("ID da matrícula: ", 1)
    aluno = localizar_aluno_por_id(aluno_id)
    if not aluno:
        print("Aluno não encontrado.")
    else:
        aluno["status"] = "Inativo" if aluno["status"] == "Ativo" else "Ativo"
        print(f"Status de {aluno['nome']} alterado para {aluno['status']}.")
    pausar()


def ativar_plano_aluno():
    """Vincula um plano ativo ao aluno selecionado e ativa sua matrícula."""
    print("\n--- ATIVAR / TROCAR PLANO DO ALUNO ---")
    if not dados.alunos:
        print("Nenhum aluno cadastrado. Use a opção 1 para cadastrar.")
        pausar()
        return

    alunos_ordenados = sorted(dados.alunos, key=lambda item: item["id"])
    print("\nAlunos cadastrados:")
    for item in alunos_ordenados:
        print(
            f"ID {item['id']} - {item['nome']} | "
            f"Plano: {proximo_nome_plano(item['plano_id'])} | "
            f"Status: {item['status']}"
        )

    aluno_id = ler_inteiro("\nDigite o ID da matrícula: ", 1)
    aluno = localizar_aluno_por_id(aluno_id)
    if aluno is None:
        print("Aluno não encontrado.")
        pausar()
        return

    planos_ativos = [plano for plano in dados.planos if plano["ativo"]]
    if not planos_ativos:
        print("Não há planos ativos. Cadastre ou ative um plano primeiro.")
        pausar()
        return

    print("\nPlanos disponíveis:")
    for plano in planos_ativos:
        print(
            f"{plano['id']} - {plano['nome']} | "
            f"R$ {plano['preco']:.2f} | {plano['duracao']} dias"
        )

    plano_id = ler_inteiro("Digite o ID do plano desejado: ", 1)
    plano = next((item for item in planos_ativos if item["id"] == plano_id), None)
    if plano is None:
        print("Plano não encontrado ou inativo. Nenhuma alteração foi realizada.")
    else:
        aluno["plano_id"] = plano_id
        aluno["status"] = "Ativo"
        print(f"Plano '{plano['nome']}' vinculado com sucesso a {aluno['nome']}.")
        print("Matrícula do aluno: ATIVA.")
    pausar()


def menu_alunos():
    while True:
        print("\n" + "-" * 44)
        print("             GESTÃO DE ALUNOS")
        print("-" * 44)
        print("1 - Cadastrar aluno")
        print("2 - Consultar aluno")
        print("3 - Listar todos os alunos")
        print("4 - Alterar aluno")
        print("5 - Excluir aluno")
        print("6 - Ativar / inativar aluno")
        print("7 - Ativar / trocar plano do aluno")
        print("0 - Voltar ao menu principal")
        opcao = input("\nEscolha: ").strip()

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            consultar_aluno()
        elif opcao == "3":
            listar_alunos()
        elif opcao == "4":
            alterar_aluno()
        elif opcao == "5":
            excluir_aluno()
        elif opcao == "6":
            alterar_status_aluno()
        elif opcao == "7":
            ativar_plano_aluno()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
            pausar()
