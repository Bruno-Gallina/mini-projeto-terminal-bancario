from decimal import Decimal

from entidades import TipoConta
from operacoes.banco import Banco
from utilitarios import ErroBancario


MENU = """
Mini Projeto - Terminal Bancário
1. Cadastrar titular
2. Abrir conta
3. Depositar
4. Sacar
5. Transferir
6. Consultar extrato
0. Sair
"""


def moeda(valor: Decimal) -> str:
    sinal = "-" if valor < 0 else ""
    quantia = format(valor.copy_abs(), ".2f").replace(".", ",")
    return f"{sinal}R$ {quantia}"


def ler_numero(pergunta: str) -> int:
    try:
        return int(input(pergunta))
    except ValueError:
        raise ErroBancario("Informe o número da conta em algarismos.") from None


def abrir_conta(banco: Banco) -> None:
    cpf = input("CPF do titular: ")
    escolha = input("Tipo de conta (1. Corrente / 2. Poupança): ").strip()
    tipo = {"1": TipoConta.CORRENTE, "2": TipoConta.POUPANCA}.get(escolha)
    if tipo is None:
        raise ErroBancario("Escolha 1 para corrente ou 2 para poupança.")

    conta = banco.abrir_conta(cpf, tipo)
    print(f"Conta {conta.numero} aberta para {conta.titular.nome} ({conta.tipo.value}).")


def mostrar_extrato(banco: Banco, numero: int) -> None:
    conta = banco.consultar_conta(numero)
    itens = banco.extrato(numero)
    saldo = banco.saldo(numero)
    disponivel = None
    if conta.tipo is TipoConta.CORRENTE:
        disponivel = banco.saldo(numero, incluir_limite=True)

    print(f"\nExtrato da conta {numero} | {conta.titular.nome} | {conta.tipo.value}")
    if not itens:
        print("Nenhuma movimentação.")

    for item in itens:
        if item.origem == numero:
            descricao = "Saque" if item.destino is None else f"Transferência enviada à conta {item.destino}"
            sinal = "-"
        else:
            descricao = "Depósito" if item.origem is None else f"Transferência recebida da conta {item.origem}"
            sinal = "+"
        print(f"{item.data:%d/%m/%Y %H:%M:%S} | {descricao} | {sinal}{moeda(item.valor)}")

    print(f"Saldo da conta: {moeda(saldo)}")
    if disponivel is not None:
        print(f"Disponível com cheque especial: {moeda(disponivel)}")


def executar_menu(banco: Banco) -> None:
    while True:
        print(MENU)
        opcao = input("Opção: ").strip()
        try:
            match opcao:
                case "1":
                    titular = banco.cadastrar_titular(input("Nome: "), input("CPF: "))
                    print(f"Titular {titular.nome} cadastrado.")
                case "2":
                    abrir_conta(banco)
                case "3":
                    numero = ler_numero("Conta para depósito: ")
                    banco.depositar(numero, input("Valor em reais: "))
                    print("Depósito registrado.")
                case "4":
                    numero = ler_numero("Conta para saque: ")
                    banco.sacar(numero, input("Valor em reais: "))
                    print("Saque registrado.")
                case "5":
                    origem = ler_numero("Conta de origem: ")
                    destino = ler_numero("Conta de destino: ")
                    banco.transferir(origem, destino, input("Valor em reais: "))
                    print("Transferência registrada.")
                case "6":
                    mostrar_extrato(banco, ler_numero("Número da conta: "))
                case "0":
                    print("Sessão encerrada.")
                    return
                case _:
                    print("Escolha uma opção do menu.")
        except ErroBancario as erro:
            print(f"Operação recusada. {erro}")


def main() -> None:
    executar_menu(Banco())


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSessão encerrada.")
