class solut:
    
    # Lendo valor inteiro N
    N = int(input())
    x = 0 # valor a ser incrementado dez mil vezes (é coisa pra caralho, pai amado)
    
    while x <= 10000:
        if x % N == 2:
            print(x)
        
        x += 1     