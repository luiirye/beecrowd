class Solut:
    
    # Quer saber o que? Quantas cobaias FORAM utilizadas
    # E o PERCENTUAL de cada tipo de cobaia.
    # Três tipos de cobaias: Sapos, ratos, coelhos.
    
    # Valor inteiro N (Quantidades de testes)
    N = int(input())
    # Dicionário para armazenar as cobaias como chaves, e números como valores das chaves.
    exp = {"C": 0, "R": 0, "S": 0}
    
    for i in range(N):
        quantidade, tipo = input().split()
        exp[tipo] += int(quantidade) # Adiciona chave e valor para essa chave.
    
    total_geral = sum(exp.values()) 
    print(f'Total: {total_geral} cobaias')
    print(f'Total de coelhos: {exp["C"]}')
    print(f'Total de ratos: {exp["R"]}')
    print(f'Total de sapos: {exp["S"]}')
    print(f'Percentual de coelhos: {exp["C"] * 100 / total_geral:.2f} %')
    print(f'Percentual de ratos: {exp["R"] * 100 / total_geral:.2f} %')
    print(f'Percentual de sapos: {exp["S"] * 100 / total_geral:.2f} %')