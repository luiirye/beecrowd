class solut:
    
    n = int(input()) # Valor inteiro N
    
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(f'{i}^2 = {i ** 2}')