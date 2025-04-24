'''try:
    n1 = int(input('Número 1: '))
    n2 = int(input('Número 2: '))
    resultado = n1 / n2
    print(resultado)
except Exception as erro:
    print(f'Ocorreu um erro: {erro}')
'''
while True:
    try:
        n1 = int(input('Número 1: '))
        n2 = int(input('Número 2: '))
        resultado = n1 / n2
        print(resultado)
    except ValueError:
        print(f'Digite apenas números inteiros')
    except ZeroDivisionError:
        print(f'Não é possível dividir por zero')
    except Exception as erro:
        print(f'Ocorreu um erro: {erro}')
    continuar = input('Deseja continuar? [s/n] ').strip().lower()
    if 'n' in continuar:
        print('Você escolheu sair')
        break
    elif 's' not in continuar:
        print('Opção inválida')
        continuar = input('Deseja continuar? [s/n] ').strip().lower()
        if 'n' in continuar:
            print('Você escolheu sair')
            break
        elif 's' not in continuar:
            print('Opção inválida')
            ''
        else:
            print('Você escolheu continuar')    
    else:
        print('Você escolheu continuar')
    