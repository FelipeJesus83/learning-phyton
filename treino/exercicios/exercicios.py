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

while True:
    print('-- Exercicios --')
    print('1 - Filtrar listas')
    print('2 - Formatacao CTF')
    print('3 - Sair')
    try:
        opc = int(input('Oque deseja fazer: '))
        if opc ==1:
            filtra_lst()
        elif opc == 2:
            formatacao_ctf()
        elif opc == 3:
            break
        else:
            print('Opcao ivalida!')
    except:
        ValueError('Digite um valor numerico valido!')
            
        


