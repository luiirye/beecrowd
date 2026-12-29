class solut:
    
    lista = list()
    maior = 0
    posicao = 0
    
    for i in range(1, 101):
        x = int(input())
        lista.append(x)
        
    maior = max(lista)
    posicao = lista.index(maior)
    
    print(maior)
    print(posicao + 1)

# Aqui é ir na fé, muitos testes rsrs