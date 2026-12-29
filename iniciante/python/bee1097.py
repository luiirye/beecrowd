class Solut: 
    
    for i in range(1, 10, 2): #Sempre lembrando que no passo FIM, é preciso acrescentar um número extra pois é ignorado o último
        for j in range(i + 6, i + 3, -1):
            print(f'I={i} J={j}')