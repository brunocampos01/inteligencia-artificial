'''
Sequential Search

**Computational complexity**:
 - Best case = 1
 - Worst case = n
 - Average case = n/2

**Advantages**:
 - Simple
 - Good for small data

**Disadvantages**:
 - O(n): slow for big data
'''


def busca_sequencial_for(lista, valor_procurado):
    for item in lista:
        if item == valor_procurado:
            return True
    return False


def busca_sequencial_while(lista, valor_procurado):
    indice = 0
    while indice < len(lista):
        if lista[indice] == valor_procurado:
            return True
        indice += 1
    return False


if __name__ == '__main__':
    lista = [1, 2, 32, 8, 17, 19, 42, 13, 0]
    print(busca_sequencial_for(lista, 13))
    print(busca_sequencial_while(lista, 3))

    # love python
    print("\nlove python")
    print(42 in lista)
