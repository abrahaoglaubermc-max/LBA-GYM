from . import dados
from .validacoes import ler_texto, ler_inteiro, ler_decimal, confirmar, pausar


def localizar_plano(plano_id):
    for plano in dados.planos:
        if plano["id"] == plano_id:
            return plano
    return None


def listar_planos():
    print("\n" + "=" * 68)
    print("                         PLANOS DA ACADEMIA")
    print("=" * 68)
    if not dados.planos:
        print("Nenhum plano cadastrado.")
    else:
        print(f"{'ID':<5} {'PLANO':<22} {'PREÇO':<14} {'DIAS':<10} {'STATUS':<10}")
        print("-" * 68)
        for plano in dados.planos:
            status = "Ativo" if plano["ativo"] else "Inativo"
            print(
                f"{plano['id']:<5} {plano['nome'][:21]:<22} "
                f"R$ {plano['preco']:<10.2f} {plano['duracao']:<10} {status:<10}"
            )
    print("=" * 68)
    pausar()


def cadastrar_plano():
    print("\n--- CADASTRO DE PLANO ---")
    nome = ler_texto("Nome do plano: ")
    if any(p["nome"].lower() == nome.lower() for p in dados.planos):
        print("Já existe um plano com esse nome.")
        pausar()
        return

    preco = ler_decimal("Preço mensal (R$): ", 0.01)
    duracao = ler_inteiro("Duração em dias: ", 1, 365)
    ativo = confirmar("Deseja deixar o plano ativo imediatamente?")

    plano = {
        "id": dados.proximo_id_plano,
        "nome": nome,
        "preco": preco,
        "duracao": duracao,
        "ativo": ativo
    }
    dados.planos.append(plano)
    dados.proximo_id_plano += 1
    estado = "ativo" if ativo else "inativo"
    print(f"Plano '{nome}' cadastrado com sucesso ({estado})!")
    pausar()


def consultar_plano():
    print("\n--- CONSULTAR PLANO ---")
    termo = ler_texto("Digite o ID ou nome do plano: ").strip().lower()
    encontrados = [
        p for p in dados.planos
        if termo == str(p["id"]) or termo in str(p["nome"]).lower()
    ]
    if not encontrados:
        print("Nenhum plano encontrado.")
    else:
        for plano in encontrados:
            quantidade = sum(1 for a in dados.alunos if a["plano_id"] == plano["id"])
            print("-" * 40)
            print(f"ID: {plano['id']}")
            print(f"Nome: {plano['nome']}")
            print(f"Preço: R$ {plano['preco']:.2f}")
            print(f"Duração: {plano['duracao']} dias")
            print(f"Status: {'Ativo' if plano['ativo'] else 'Inativo'}")
            print(f"Alunos vinculados: {quantidade}")
    pausar()


def alterar_plano():
    print("\n--- ALTERAR PLANO ---")
    plano_id = ler_inteiro("ID do plano: ", 1)
    plano = localizar_plano(plano_id)
    if not plano:
        print("Plano não encontrado.")
        pausar()
        return

    print("Deixe vazio para manter o valor atual.")
    nome = input(f"Nome [{plano['nome']}]: ").strip()
    if nome:
        repetido = any(
            p["nome"].lower() == nome.lower() and p["id"] != plano_id
            for p in dados.planos
        )
        if repetido:
            print("Já existe outro plano com esse nome. Nome mantido.")
        else:
            plano["nome"] = nome

    preco = input(f"Preço [{plano['preco']:.2f}]: ").strip()
    if preco:
        try:
            valor = float(preco.replace(",", "."))
            if valor > 0:
                plano["preco"] = valor
            else:
                print("O preço deve ser maior que zero. Valor mantido.")
        except ValueError:
            print("Preço inválido. Valor mantido.")

    duracao = input(f"Duração em dias [{plano['duracao']}]: ").strip()
    if duracao:
        try:
            dias = int(duracao)
            if 1 <= dias <= 365:
                plano["duracao"] = dias
            else:
                print("Duração inválida. Valor mantido.")
        except ValueError:
            print("Duração inválida. Valor mantido.")

    print("Plano atualizado.")
    pausar()


def excluir_plano():
    print("\n--- EXCLUIR PLANO ---")
    plano_id = ler_inteiro("ID do plano: ", 1)
    plano = localizar_plano(plano_id)
    if not plano:
        print("Plano não encontrado.")
    elif any(a["plano_id"] == plano_id for a in dados.alunos):
        print("Não é possível excluir: existem alunos vinculados a esse plano.")
        print("Altere o plano dos alunos antes de tentar excluir.")
    elif confirmar(f"Confirma a exclusão do plano {plano['nome']}?"):
        dados.planos.remove(plano)
        print("Plano excluído com sucesso.")
    else:
        print("Operação cancelada.")
    pausar()


def alterar_status_plano():
    print("\n--- ATIVAR / INATIVAR PLANO ---")
    if not dados.planos:
        print("Nenhum plano cadastrado. Use a opção 1 para cadastrar.")
        pausar()
        return

    plano_id = ler_inteiro("ID do plano: ", 1)
    plano = localizar_plano(plano_id)
    if not plano:
        print("Plano não encontrado.")
    else:
        plano["ativo"] = not plano["ativo"]
        print(f"Plano '{plano['nome']}' agora está {'ATIVO' if plano['ativo'] else 'INATIVO'}.")
    pausar()


def menu_planos():
    while True:
        print("\n" + "-" * 44)
        print("             GESTÃO DE PLANOS")
        print("-" * 44)
        print("1 - Cadastrar plano")
        print("2 - Consultar plano")
        print("3 - Listar planos")
        print("4 - Alterar plano")
        print("5 - Excluir plano")
        print("6 - Ativar / inativar plano")
        print("0 - Voltar ao menu principal")
        opcao = input("\nEscolha: ").strip()

        if opcao == "1":
            cadastrar_plano()
        elif opcao == "2":
            consultar_plano()
        elif opcao == "3":
            listar_planos()
        elif opcao == "4":
            alterar_plano()
        elif opcao == "5":
            excluir_plano()
        elif opcao == "6":
            alterar_status_plano()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
            pausar()
