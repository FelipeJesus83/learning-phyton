import random

def two_sum(nums, alvo):
    """
    Algoritmo Two Sum Otimizado O(n) usando Hash Map (Dicionario).
    Descobre os indices dos dois numeros que somados resultam no alvo.
    """
    caderno = {}
    for i, num in enumerate(nums):
        pcr = alvo - num
        if pcr not in caderno:
            caderno[num] = i
        else:
            return [caderno[pcr], i]
    return []

cenarios = {
    1: {"lista": list(range(1, 1001)), "alvo": 500},   
    2: {"lista": list(range(1, 1001)), "alvo": 999},   
    3: {"lista": list(range(1, 1001)), "alvo": 1500},  
    4: {"lista": list(range(1, 1001)), "alvo": 1999},  
    5: {"lista": list(range(500, 1501)), "alvo": 2400} 
}

while True:
    print("""
========================================
       ALGORITMO TWO SUM (O(n))
========================================
1 - Two Sum (Lista e Alvo Sorteados)
2 - Sair
========================================
""")
    try:
        opc = int(input('Escolha: '))

        if opc == 1:
            srt = random.randint(1, 5)
            cena_atual = cenarios[srt]
            print(f"\n[Cenario Nivel {srt} - Lista com 1.000 numeros]")
            print(f"Alvo a ser encontrado: {cena_atual['alvo']}")
            
            resultado = two_sum(cena_atual['lista'], cena_atual['alvo'])
            print(f"Indices encontrados: {resultado}\n")
        elif opc == 2:
            print("Encerrando programa...")
            break
        else:
            print('Opcao invalida! Digite 1 ou 2.')

    except ValueError:
        print('Erro: Digite apenas numeros inteiros!')

