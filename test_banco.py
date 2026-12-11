import unittest
from decimal import Decimal

from banco import Banco, ErroBancario, TipoConta


class BancoTest(unittest.TestCase):
    def setUp(self):
        self.banco = Banco()
        self.banco.cadastrar_titular("Ana", "00000000001")
        self.origem = self.banco.abrir_conta("00000000001", TipoConta.POUPANCA).numero
        self.destino = self.banco.abrir_conta("00000000001", TipoConta.CORRENTE).numero
        self.banco.depositar(self.origem, "100,00")

    def test_transferencia_em_ambos_os_extratos(self):
        self.banco.transferir(self.origem, self.destino, "35,40")
        self.banco.transferir(self.origem, self.destino, Decimal("0.01"))
        self.assertEqual(self.banco.saldo(self.origem), Decimal("64.59"))
        self.assertEqual(self.banco.saldo(self.destino), Decimal("35.41"))
        self.assertEqual(self.banco.extrato(self.origem)[1:], self.banco.extrato(self.destino))
        self.assertIs(self.banco.extrato(self.origem)[-1], self.banco.extrato(self.destino)[-1])

    def test_transferencias_recusadas_preservam_extratos(self):
        extrato = self.banco.extrato(self.origem)
        for destino, valor in (
            (self.destino, "100,01"), (999, "0,01"), (self.origem, "0,01"),
            (self.destino, "0,001"), (self.destino, Decimal("NaN")),
        ):
            with self.subTest(destino=destino, valor=valor):
                with self.assertRaises(ErroBancario):
                    self.banco.transferir(self.origem, destino, valor)
        self.assertEqual(self.banco.extrato(self.origem), extrato)
        self.assertEqual(self.banco.extrato(self.destino), ())

    def test_cheque_especial_da_conta_corrente(self):
        self.banco.transferir(self.destino, self.origem, "500,00")
        self.assertEqual(self.banco.saldo(self.destino), Decimal("-500.00"))
        with self.assertRaises(ErroBancario):
            self.banco.sacar(self.destino, "0,01")

    def test_nova_sessao_comeca_sem_contas(self):
        with self.assertRaises(ErroBancario):
            Banco().consultar_conta(self.origem)
