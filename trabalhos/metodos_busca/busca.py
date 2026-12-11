"""
8-puzzle resolvido com Custo Uniforme e A* (Russell & Norvig).

Representação do estado: tupla com 9 inteiros (linha a linha), 0 é o espaço vazio.
Fronteira: heap de prioridade ordenado por f(n) = g(n) + h(n).
Nodos fechados: set com os estados já expandidos.
"""
import heapq
import itertools
import random

LADO = 3
META = (0, 1, 2, 3, 4, 5, 6, 7, 8)
# posição (linha, coluna) de cada peça no estado meta
POSICAO_META = {peca: divmod(indice, LADO) for indice, peca in enumerate(META)}
# deslocamentos do espaço vazio: cima, baixo, esquerda, direita
MOVIMENTOS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def eh_soluvel(estado):
    """Um 8-puzzle é solucionável quando o número de inversões tem a mesma paridade da meta."""
    def inversoes(e):
        pecas = [p for p in e if p != 0]
        return sum(1 for i, j in itertools.combinations(range(len(pecas)), 2) if pecas[i] > pecas[j])

    return inversoes(estado) % 2 == inversoes(META) % 2


def gerador_estado_aleatorio():
    """Gera um estado aleatório sempre solucionável."""
    while True:
        estado = tuple(random.sample(range(LADO * LADO), LADO * LADO))
        if eh_soluvel(estado):
            return estado


def eh_estado_final(estado):
    return estado == META


def expandir(estado):
    """Retorna os estados filhos gerados ao mover o espaço vazio."""
    vazio = estado.index(0)
    linha, coluna = divmod(vazio, LADO)
    filhos = []
    for dl, dc in MOVIMENTOS:
        nl, nc = linha + dl, coluna + dc
        if 0 <= nl < LADO and 0 <= nc < LADO:
            destino = nl * LADO + nc
            novo = list(estado)
            novo[vazio], novo[destino] = novo[destino], novo[vazio]
            filhos.append(tuple(novo))
    return filhos


def h0(estado):
    """Sem heurística: transforma o A* em busca de custo uniforme."""
    return 0


def h1(estado):
    """Número de peças fora do lugar (o espaço vazio não conta, senão a heurística não é admissível)."""
    return sum(1 for indice, peca in enumerate(estado) if peca != 0 and peca != META[indice])


def h2(estado):
    """Soma das distâncias de Manhattan de cada peça até a sua posição na meta (sem o espaço vazio)."""
    total = 0
    for indice, peca in enumerate(estado):
        if peca == 0:
            continue
        linha, coluna = divmod(indice, LADO)
        linha_meta, coluna_meta = POSICAO_META[peca]
        total += abs(linha - linha_meta) + abs(coluna - coluna_meta)
    return total


HEURISTICAS = {
    'custo_uniforme': h0,
    'heuristica_simples': h1,
    'heuristica_distancia': h2,
}


def buscar(tipo_busca, estado_inicial):
    """
    A* genérico. Retorna um dict com o caminho (lista de estados) e as estatísticas,
    ou None se o estado não tiver solução.
    """
    heuristica = HEURISTICAS[tipo_busca]
    desempate = itertools.count()  # evita comparar estados quando f(n) empata

    fronteira = [(heuristica(estado_inicial), next(desempate), estado_inicial)]
    custo = {estado_inicial: 0}
    pai = {estado_inicial: None}
    fechados = set()
    total_nodos_visitados = 0
    total_nodos_criados = 0
    maior_fronteira = 1

    while fronteira:
        _, _, estado = heapq.heappop(fronteira)
        if estado in fechados:
            continue  # entrada antiga na heap, já existe um caminho melhor
        fechados.add(estado)
        total_nodos_visitados += 1

        if eh_estado_final(estado):
            caminho = []
            while estado is not None:
                caminho.append(estado)
                estado = pai[estado]
            caminho.reverse()
            return {
                'caminho': caminho,
                'total_nodos_visitados': total_nodos_visitados,
                'total_nodos_criados': total_nodos_criados,
                'maior_fronteira': maior_fronteira,
            }

        for filho in expandir(estado):
            total_nodos_criados += 1
            novo_custo = custo[estado] + 1
            if filho not in fechados and novo_custo < custo.get(filho, float('inf')):
                custo[filho] = novo_custo
                pai[filho] = estado
                heapq.heappush(fronteira, (novo_custo + heuristica(filho), next(desempate), filho))

        maior_fronteira = max(maior_fronteira, len(fronteira))

    return None


def imprime_tabuleiro(estado):
    for linha in range(LADO):
        print(list(estado[linha * LADO:(linha + 1) * LADO]))


def imprime_resultado(resultado):
    if resultado is None:
        print('Estado sem solução.')
        return

    print('Fim de jogo!\n')
    print('O total de nodos visitados:', resultado['total_nodos_visitados'])
    print('O total de nodos expandidos/criados:', resultado['total_nodos_criados'])
    print('O maior tamanho da fronteira durante a busca:', resultado['maior_fronteira'])

    print('\nCaminho para a solução:')
    for passo, estado in enumerate(resultado['caminho']):
        print(f'Passo {passo}')
        imprime_tabuleiro(estado)
    # o tamanho do caminho é o número de movimentos (o estado inicial não conta)
    print('Tamanho do caminho:', len(resultado['caminho']) - 1)


def main():
    # estado teste; use gerador_estado_aleatorio() para um tabuleiro aleatório
    estado_inicial = (1, 2, 3, 4, 0, 5, 8, 6, 7)
    print('Estado inicial')
    imprime_tabuleiro(estado_inicial)

    print('\nMeta para ganhar')
    imprime_tabuleiro(META)

    opcoes = list(HEURISTICAS)
    print('\nAlgoritmos de busca:')
    print('1: Custo Uniforme (sem heurística)')
    print('2: A* com heurística simples (peças fora do lugar)')
    print('3: A* com heurística de Distância Manhattan')

    escolha = input('Informe uma opção: ').strip()
    if escolha not in ('1', '2', '3'):
        print('Opção inválida.')
        return

    print('\nProcessando ...\n')
    imprime_resultado(buscar(opcoes[int(escolha) - 1], estado_inicial))


if __name__ == '__main__':
    main()
