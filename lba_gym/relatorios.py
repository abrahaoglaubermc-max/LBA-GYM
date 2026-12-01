from . import dados
from .validacoes import pausar


def mostrar_dashboard():
    total_alunos = len(dados.alunos)
    alunos_ativos = sum(1 for a in dados.alunos if a["status"] == "Ativo")
    alunos_inativos = total_alunos - alunos_ativos
    planos_ativos = sum(1 for p in dados.planos if p["ativo"])
    receita_potencial = 0.0

    for aluno in dados.alunos:
        if aluno["status"] == "Ativo":
            for plano in dados.planos:
                if plano["id"] == aluno["plano_id"]:
                    receita_potencial += float(plano["preco"])
                    break

    print("\n" + "=" * 54)
    print("                 PAINEL DA ACADEMIA")
    print("=" * 54)
    print(f"Total de alunos cadastrados: {total_alunos}")
    print(f"Alunos ativos:               {alunos_ativos}")
    print(f"Alunos inativos:             {alunos_inativos}")
    print(f"Planos cadastrados:          {len(dados.planos)}")
    print(f"Planos ativos:               {planos_ativos}")
    print("-" * 54)
    print(f"Receita mensal potencial:    R$ {receita_potencial:.2f}")
    print("\n* Estimativa baseada nos planos dos alunos ativos.")
    print("* Não representa pagamentos efetivamente recebidos.")
    print("=" * 54)
    pausar()


def relatorio_por_plano():
    print("\n" + "=" * 54)
    print("             ALUNOS POR PLANO")
    print("=" * 54)
    if not dados.planos:
        print("Não existem planos cadastrados.")
    else:
        for plano in dados.planos:
            quantidade = sum(
                1 for aluno in dados.alunos
                if aluno["plano_id"] == plano["id"] and aluno["status"] == "Ativo"
            )
            print(f"{plano['nome']}: {quantidade} aluno(s) ativo(s)")
    print("=" * 54)
    pausar()
