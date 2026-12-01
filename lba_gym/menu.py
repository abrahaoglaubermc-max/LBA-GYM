from .alunos import menu_alunos
from .planos import menu_planos
from .relatorios import mostrar_dashboard, relatorio_por_plano
from .validacoes import pausar


def cabecalho():
    print("\n" * 2)
    print("=" * 58)
    print("                 L B A   G Y M")
    print("             SISTEMA DE GESTÃO DE ACADEMIA")
    print("=" * 58)


def executar_sistema():
    while True:
        cabecalho()
        print("MENU PRINCIPAL")
        print("1 - Gestão de alunos")
        print("2 - Gestão de planos")
        print("3 - Painel / indicadores")
        print("4 - Relatório de alunos por plano")
        print("0 - Encerrar sistema")
        opcao = input("\nDigite a opção desejada: ").strip()

        if opcao == "1":
            menu_alunos()
        elif opcao == "2":
            menu_planos()
        elif opcao == "3":
            mostrar_dashboard()
        elif opcao == "4":
            relatorio_por_plano()
        elif opcao == "0":
            print("\nObrigado por utilizar o LBA GYM!")
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida. Escolha uma opção do menu.")
            pausar()
