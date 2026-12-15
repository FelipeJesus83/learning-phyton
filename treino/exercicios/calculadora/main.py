from operacoes import somar,subtrai,dividir,mutiplicar

if __name__ == '__main__':
    tst = [somar,subtrai,dividir,mutiplicar]
    nomes = {somar:'Somar',subtrai:'Subtracao',mutiplicar:'Mutiplicacao',dividir:'Divisao'}
    simbolos = {somar:'+',subtrai:'-',dividir:'/',mutiplicar:'*'}
    try:
        a = float(input('Digite o primeiro numero: '))
        b = float(input('Digite o segundo numero: '))
    except ValueError:
        ('Digite um valor numerico valido')
    else:
        for funcao in tst:
            try:
                resultado = funcao(a,b)
                print(f'{nomes[funcao]}: {a} {simbolos[funcao]} {b} = {resultado:.2f}')
            except ZeroDivisionError:
                print(f'{nomes[funcao]}: error,divisao por zero')
