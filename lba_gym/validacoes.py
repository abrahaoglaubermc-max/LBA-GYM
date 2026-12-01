def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Campo obrigatório. Digite um valor válido.")


def ler_inteiro(mensagem, minimo=None, maximo=None):
    while True:
        entrada = input(mensagem).strip()
        try:
            valor = int(entrada)
            if minimo is not None and valor < minimo:
                print(f"O valor deve ser maior ou igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"O valor deve ser menor ou igual a {maximo}.")
                continue
            return valor
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_decimal(mensagem, minimo=None):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if minimo is not None and valor < minimo:
                print(f"O valor deve ser maior ou igual a {minimo:.2f}.")
                continue
            return valor
        except ValueError:
            print("Digite um valor numérico válido.")


def ler_email():
    while True:
        email = input("E-mail: ").strip().lower()
        if "@" in email and "." in email.split("@")[-1]:
            return email
        print("E-mail inválido. Tente novamente.")


def ler_cpf():
    while True:
        cpf = input("CPF (11 dígitos): ").strip()
        numeros = "".join(ch for ch in cpf if ch.isdigit())
        if len(numeros) == 11:
            return numeros
        print("CPF inválido. Informe exatamente 11 dígitos numéricos.")


def confirmar(mensagem):
    while True:
        resp = input(f"{mensagem} (S/N): ").strip().lower()
        if resp in ("s", "sim"):
            return True
        if resp in ("n", "nao", "não"):
            return False
        print("Resposta inválida. Digite S para sim ou N para não.")


def pausar():
    input("\nPressione ENTER para continuar...")
