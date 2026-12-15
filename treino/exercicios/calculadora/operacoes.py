def subtrai(nm1,nm2):
    return nm1 - nm2

def somar(nm1,nm2):
    return nm1 + nm2

def dividir(nm1,nm2):
    try:
        return nm1 / nm2
    except ZeroDivisionError:
        raise ValueError('Divisao por zero')
    except TypeError:
        raise TypeError('Use numeros')

def mutiplicar(nm1,nm2):
    return nm1 * nm2

