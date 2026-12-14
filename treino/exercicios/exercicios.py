#Exercicio 1
def filtra_lst():
    lista_grande = [
        'ler_docs', 'ler_docs', 'chat_feeling', 'summarize', 'call_func',
        'ler_docs', 'chat_feeling', 'start', 'end', 'debug', 'start',
        'ler_docs', 'ler_docs', 'ler_docs', 'user_request', 'admin_acess',
        'ler_docs', 'chat_feeling', 'error_log', 'call_func', 'user_request'
        ]
    lst = []
    for item in lista_grande:
        if item not in lst:
            lst.append(item)
    print(f'Lista normal: {lista_grande}')
    print('-'* 70)
    print(f'Lista filtrada: {lst}')

#Exercicio 2
def formatacao_ctf():
    notes_fedback = input('Texto: ').strip().lower()
    xotes_fedback = []
    for carac in notes_fedback:
        if carac == 'n' or carac == 'm':
            xotes_fedback.append('x')
        else:
            xotes_fedback.append(carac)
    x = ''.join(xotes_fedback)
    print(f'Palavra normal: {notes_fedback}')
    print('-'*25)
    print(f'Palavra criptografada: {x}')

#Exercicio 3
def texto_lista():
    lst = []
    a = '10,20,30,40,50,60,70,80,90'
    a.split(',')
    for pedido in a:
        int = int(pedido)
        lst.append(int)
    print(f'Entrada: {a}')
    print('-'* 15)
    print(f'Saida: {lst}')

#Exercicio 4
def valida_senha():
    print('--- Validador de senha ---')
    tem_maiscula = False
    tem_numero = False
    senha = input('Digite uma senha: ')

    if len(senha) >=8:
            for char in senha:
                if char.isupper():
                    tem_maiscula = True
                if char.isdigit():
                    tem_numero =  True

    if tem_numero and tem_maiscula:
        print('Segura')
    else:
        print('Fraca')


while True:
    print('-- Exercicios --')
    print('1 - Filtrar listas')
    print('2 - Formatacao CTF')
    print('3 - Texto -- Lista')
    print('4 - Valida senha')
    print('5 - Sair')
    try:
        opc = int(input('Oque deseja fazer: '))
        if opc ==1:
            filtra_lst()
        elif opc == 2:
            formatacao_ctf()
        elif opc == 3:
            texto_lista()
        elif opc == 4:
            valida_senha()
        elif opc == 5:
            break
        else:
            print('Opcao ivalida!')
    except:
        ValueError('Digite um valor numerico valido!')
            
        


