from datetime import datetime
from decimal import Decimal

from entidades import Conta, Lancamento, TipoConta, Titular
from utilitarios import ErroBancario, converter_valor, cpf_sem_mascara, em_centavos, em_reais


class Banco:
    def __init__(self) -> None:
        self._titulares: dict[str, Titular] = {}
        self._contas: dict[int, Conta] = {}
        self._lancamentos: list[Lancamento] = []

    def cadastrar_titular(self, nome: str, cpf: str) -> Titular:
        nome = nome.strip()
        cpf = cpf_sem_mascara(cpf)
        if not nome:
            raise ErroBancario("Informe o nome do titular.")
        if cpf in self._titulares:
            raise ErroBancario("Este CPF já está cadastrado.")

        titular = Titular(nome, cpf)
        self._titulares[cpf] = titular
        return titular

    def abrir_conta(self, cpf: str, tipo: TipoConta) -> Conta:
        titular = self._titulares.get(cpf_sem_mascara(cpf))
        if titular is None:
            raise ErroBancario("Cadastre o titular antes de abrir a conta.")

        numero = len(self._contas) + 1
        conta = Conta(numero, titular, tipo)
        self._contas[numero] = conta
        return conta

    def consultar_conta(self, numero: int) -> Conta:
        conta = self._contas.get(numero)
        if conta is None:
            raise ErroBancario(f"A conta {numero} não existe.")
        return conta

    def extrato(self, numero: int) -> tuple[Lancamento, ...]:
        self.consultar_conta(numero)
        return tuple(item for item in self._lancamentos if numero in (item.origem, item.destino))

    def saldo(self, numero: int, *, incluir_limite: bool = False) -> Decimal:
        conta = self.consultar_conta(numero)
        centavos = em_centavos(conta.tipo.limite) if incluir_limite else 0
        for item in self.extrato(numero):
            valor = em_centavos(item.valor)
            centavos += -valor if item.origem == numero else valor
        return em_reais(centavos)

    def depositar(self, conta: int, entrada: str | Decimal) -> None:
        valor = converter_valor(entrada)
        self.consultar_conta(conta)
        self._lancamentos.append(Lancamento(datetime.now(), valor, None, conta))

    def sacar(self, conta: int, entrada: str | Decimal) -> None:
        valor = converter_valor(entrada)
        self._verificar_debito(conta, valor)
        self._lancamentos.append(Lancamento(datetime.now(), valor, conta, None))

    def transferir(self, origem: int, destino: int, entrada: str | Decimal) -> None:
        if origem == destino:
            raise ErroBancario("A conta de destino deve ser diferente da conta de origem.")

        valor = converter_valor(entrada)
        self.consultar_conta(destino)
        self._verificar_debito(origem, valor)
        self._lancamentos.append(Lancamento(datetime.now(), valor, origem, destino))

    def _verificar_debito(self, numero: int, valor: Decimal) -> None:
        if valor > self.saldo(numero, incluir_limite=True):
            raise ErroBancario("Saldo disponível insuficiente.")
