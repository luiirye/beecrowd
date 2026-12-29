class solut:
    
    # Lendo um valor inteiro N
    N = int(input())
    
    for i in range(N):
        
        # Lendo o valor N vezes
        x = int(input())
        
        if x % 2 == 0 and x < 0:
            print(f'EVEN NEGATIVE')
        if x % 2 == 0 and x > 0:
            print(f'EVEN POSITIVE')
        if x % 2 == 1 and x < 0:
            print(f'ODD NEGATIVE')
        if x % 2 == 1 and x > 0:
            print(f'ODD POSITIVE')
        if x == 0:
            print(f'NULL')            
        