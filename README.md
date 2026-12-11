# Mini Projeto - Terminal Bancário

Simulador bancário em Python com cadastro de titulares, abertura de contas corrente e poupança, depósitos, saques, transferências e extratos. O projeto usa a biblioteca padrão e mantém os dados em memória durante a sessão. Ao sair, os cadastros, saldos e extratos da sessão são descartados.

## Como executar

Com Python 3.10 ou superior, abra o terminal nesta pasta e execute o comando abaixo.

```sh
python cli.py
```

## Experimente uma transferência

Abra uma sessão nova para reproduzir o exemplo com as contas `1` e `2`.

1. Cadastre dois titulares com CPFs fictícios, como `000.000.000-01` e `000.000.000-02`.
2. Abra uma conta corrente para o primeiro titular e uma poupança para o segundo. Anote os números mostrados ao abrir cada conta.
3. Deposite `100,00` na conta `1`. Use a opção **5. Transferir** para enviar `35,40` da conta `1` para a conta `2`.
4. Use a opção **6. Consultar extrato** nas duas contas. A primeira mostra a saída de R$ 35,40 e saldo de R$ 64,60. A segunda mostra a entrada de R$ 35,40 e saldo de R$ 35,40.

## Como funciona

- `entidades/` define titulares, contas e lançamentos. `operacoes/` reúne as regras bancárias e o histórico de movimentações. `utilitarios/` valida CPFs e valores e faz a conversão entre reais e centavos.
- `cli.py` lê as opções e formata a saída no terminal. `banco.py` mantém os imports das versões anteriores funcionando.
- Os valores são validados com `Decimal`. A entrada aceita ponto ou vírgula decimal e exige um valor positivo com até duas casas decimais.
- Uma transferência gera um único lançamento com data, valor, origem e destino. Os dois extratos exibem esse lançamento como débito ou crédito, e os saldos são calculados a partir do histórico.
- Saques e transferências conferem o saldo disponível antes de registrar o lançamento. A conta corrente tem um cheque especial simulado de R$ 500,00. A poupança usa apenas o saldo depositado ou recebido.

## Testes

Na pasta do projeto, rode `python -m unittest -v`.

## Inspiração

Esta implementação independente foi inspirada no mini-projeto de sistema bancário do curso da Data Science Academy (DSA). [Fundamentos de Linguagem Python — Do Básico a Aplicações de IA](https://www.datascienceacademy.com.br/course/fundamentos-de-linguagem-python-do-basico-a-aplicacoes-de-ia)
