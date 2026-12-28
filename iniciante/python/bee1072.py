class solut:
    

    x = int(input(f''))
    
    dentro = 0 # variaǘel para contar quantos estão dentro intervalo
    fora = 0 # variável para contar quantos estão fora do intervalo
    
    for i in range(x):
        n = int(input(f''))

        if 10 <= n <= 20:
            dentro += 1
            
        else:
            fora += 1
            
    print(f'{dentro} in')
    print(f'{fora} out')