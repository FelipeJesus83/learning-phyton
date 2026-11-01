import os
from google import genai

chave = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

class Autenticacao:
    def __init__(self):
        open('banco.txt', 'a', encoding='utf-8').close()

    def lg(self):
        print('\n--- Login ---')
        try:
            cp = input('Digite seu CPF (apenas numeros): ')
            if len(cp) == 11 and cp.isdigit():
                with open('banco.txt', 'r', encoding='utf-8') as arq:
                    banco_dados = arq.read()
                if cp not in banco_dados:
                    c = input('CPF nao cadastrado. Deseja criar uma conta? (s/n): ').lower().strip()
                    if 's' in c:
                        self.cds()
                    else:
                        print('Operacao cancelada.')
                else:
                    print('\nLogin realizado com sucesso.')
                    conta = Operacoes(cp)
                    conta.menu()
            else:
                print('CPF invalido. Digite exatamente 11 digitos numericos.')
        except ValueError:
            print('Digite valores validos.')

    def cds(self):
        print('\n--- Novo Cadastro ---')
        nm = str(input('Digite seu nome completo: ')).capitalize().strip()
        try:
            cp = input('Digite seu CPF (apenas numeros): ')
            idd = int(input('Digite sua idade: '))
            if len(cp) == 11 and cp.isdigit() and 18 <= idd <= 110:
                with open('banco.txt', 'r', encoding='utf-8') as arq:
                    banco_dados = arq.read()
                if cp not in banco_dados:
                    with open('banco.txt', 'a', encoding='utf-8') as arq:
                        arq.write(f'CPF: {cp},Nome: {nm},Idade: {idd}\n')
                    print('\nConta cadastrada com sucesso.')
                    conta = Operacoes(cp)
                    conta.menu()
                else:
                    print('\nEste CPF ja possui cadastro no sistema.')
            else:
                print('\nCPF invalido ou idade fora do limite permitido (minimo 18 anos).')
        except ValueError:
            print('\nEntrada invalida. Digite apenas numeros para CPF e idade.')

    def cadastro(self):
        while True:
            print('\n=== Terminal Bank ===')
            print('1. Cadastrar nova conta')
            print('2. Entrar (Login)')
            print('3. Sair')
            i = input('Escolha uma opcao: ')
            if i == '1':
                self.cds()
            elif i == '2':
                self.lg()
            elif i == '3':
                print('\nSistema encerrado. Ate logo.')
                break
            else:
                print('\nOpcao invalida.')


class Operacoes:
    def __init__(self, cpf, saldo=0.0):
        self.cpf = cpf
        self.saldo = saldo
        open('transacoes.txt', 'a', encoding='utf-8').close()

        with open('transacoes.txt', 'r', encoding='utf-8') as arq:
            for linha in arq:
                if self.cpf in linha:
                    parte = linha.split('|')
                    tipo  = parte[1]
                    valor = float(parte[2].split('Valor:')[1])
                    if 'Deposito' in tipo:
                        self.saldo += valor
                    elif 'Saque' in tipo:
                        self.saldo -= valor

    def menu(self):
        while True:
            print(f'\n=== Painel da Conta ({self.cpf}) ===')
            print('1. Deposito')
            print('2. Saque')
            print('3. Extrato')
            print('4. Consultor IA')
            print('5. Sair da conta')

            op = input('Escolha uma opcao: ')
            
            if op == '1':
                self.deposito()
            elif op == '2':
                self.retirar()
            elif op == '3':
                self.extrato()
            elif op == '4':
                self.consultar_IA()
            elif op == '5':
                print('\nSaindo da conta...')
                break
            else:
                print('\nOpcao invalida.')

    def retirar(self):
        tipo = 'Saque'
        print('\n--- Saque ---')
        try:
            rtr = float(input('Valor do saque (R$): '))
            if 0 < rtr <= self.saldo:
                self.saldo -= rtr
                with open('transacoes.txt', 'a', encoding='utf-8') as arq:
                    arq.write(f'CPF: {self.cpf} | Tipo: {tipo} | Valor: {rtr:.2f}\n')
                print(f'Saque de R$ {rtr:.2f} realizado.')
                print(f'Saldo atual: R$ {self.saldo:.2f}')
            else:
                print('Saldo insuficiente ou valor invalido.')
        except ValueError:
            print('Digite um valor numerico valido.')

    def deposito(self):
        tipo = 'Deposito'
        print('\n--- Deposito ---')
        try:
            dep = float(input('Valor do deposito (R$): '))
            if dep > 0:
                self.saldo += dep
                with open('transacoes.txt', 'a', encoding='utf-8') as arq:
                    arq.write(f'CPF: {self.cpf} | Tipo: {tipo} | Valor: {dep:.2f}\n')
                print(f'Deposito de R$ {dep:.2f} confirmado.')
                print(f'Saldo atual: R$ {self.saldo:.2f}')
            else:
                print('O valor do deposito deve ser maior que zero.')
        except ValueError:
            print('Digite um valor numerico valido.')

    def extrato(self):
        encontrou = False
        print(f'\n=== Extrato ({self.cpf}) ===')
        with open('transacoes.txt', 'r', encoding='utf-8') as arq:
            for linha in arq:
                if self.cpf in linha:
                    print(linha.strip())
                    encontrou = True

        if encontrou:
            print(f'Saldo consolidado: R$ {self.saldo:.2f}')
        else:
            print('Nenhuma movimentacao registrada.')

    def consultar_IA(self):
        print('\n=== Consultor IA ===')
        print('Coletando historico de transacoes...')
        historico = ''
        with open('transacoes.txt', 'r', encoding='utf-8') as arq:
            for linha in arq:
                if self.cpf in linha:
                    historico += linha
        
        pergunta = input('O que deseja perguntar: ')
        prompt_completo = (
            f"Voce e o consultor financeiro do TerminalBank AI.\n"
            f"Historico de transacoes:\n{historico if historico else 'Nenhuma movimentacao anterior.'}\n"
            f"Saldo atual: R$ {self.saldo:.2f}\n\n"
            f"Pergunta: {pergunta}\n\n"
            f"Responda de forma direta, analitica e objetiva."
        )
        try:
            resp = client.models.generate_content(
                model='gemini-3.5-flash-lite',
                contents=prompt_completo
            )
            print('\nAnalise financeira:')
            print(resp.text)
        except Exception as e:
            print(f'Falha na comunicacao com a IA: {e}')


if __name__ == '__main__':
    app = Autenticacao()
    app.cadastro()
