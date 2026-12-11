"""
Trabalho 1 Problema das N-Rainhas
TIPO DE SOLUÇÃO: recursão com backtracking
Alunos: Bruno Campos, Elisa de Mattos Rosá, Filipe Voges

Uso: python algoritmo_backtracking_n_queen.py [N] [--imprimir]
"""
import sys


class NRainhas:
    def __init__(self, n_rainhas, imprimir=False):
        self.n_rainhas = n_rainhas
        self.imprimir = imprimir
        self.n_solucoes = 0

    def solucao(self):
        """Conta (e opcionalmente imprime) todas as soluções. Retorna o número de soluções."""
        self.n_solucoes = 0
        # positions[linha] = coluna da rainha naquela linha
        positions = [-1] * self.n_rainhas
        self.put_rainha(positions, 0)
        return self.n_solucoes

    def put_rainha(self, positions, linha_alvo):
        """Insere uma rainha na linha_alvo testando todas as N colunas.
        Se um local válido é encontrado, a função chama a si mesma para a próxima linha;
        ao retornar, tenta a próxima coluna (backtracking)."""
        if linha_alvo == self.n_rainhas:
            self.n_solucoes += 1
            if self.imprimir:
                self.imprime_tabuleiro(positions)
            return

        for coluna in range(self.n_rainhas):
            if self.eh_seguro(positions, linha_alvo, coluna):
                positions[linha_alvo] = coluna
                self.put_rainha(positions, linha_alvo + 1)

    @staticmethod
    def eh_seguro(positions, linha_alvo, coluna):
        """Verifica se a posição não está sob ataque das rainhas das linhas anteriores
        (mesma coluna ou mesma diagonal)."""
        for linha in range(linha_alvo):
            if positions[linha] == coluna or \
                    positions[linha] - linha == coluna - linha_alvo or \
                    positions[linha] + linha == coluna + linha_alvo:
                return False
        return True

    def imprime_tabuleiro(self, positions):
        for linha in range(self.n_rainhas):
            print(" ".join("Q" if positions[linha] == coluna else "." for coluna in range(self.n_rainhas)))
        print()


def main():
    # contar todas as soluções cresce muito rápido (N=20 tem ~39 bilhões); 8 é o caso clássico
    n_rainhas = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8
    imprimir = '--imprimir' in sys.argv
    n_solucoes = NRainhas(n_rainhas, imprimir).solucao()
    print(f"Encontradas {n_solucoes} soluções para N={n_rainhas}.")


if __name__ == "__main__":
    main()
