import random
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "trabalhos" / "metodos_busca"))
sys.path.insert(0, str(RAIZ / "trabalhos" / "n_queens"))

import busca  # noqa: E402
from busca_sequencial import busca_sequencial_for, busca_sequencial_while  # noqa: E402
from algoritmo_backtracking_n_queen import NRainhas  # noqa: E402


# ---------- busca sequencial ----------
@pytest.mark.parametrize("funcao", [busca_sequencial_for, busca_sequencial_while])
def test_busca_sequencial(funcao):
    lista = [1, 2, 32, 8, 17, 19, 42, 13, 0]
    assert funcao(lista, 13) is True
    assert funcao(lista, 3) is False
    assert funcao([], 1) is False


# ---------- 8-puzzle ----------
def test_meta_tem_heuristica_zero():
    assert busca.h1(busca.META) == 0
    assert busca.h2(busca.META) == 0


def test_expandir_canto_e_centro():
    assert len(busca.expandir(busca.META)) == 2  # vazio no canto
    assert len(busca.expandir((1, 2, 3, 4, 0, 5, 6, 7, 8))) == 4  # vazio no centro


def test_heuristicas_admissiveis_e_h2_domina_h1():
    random.seed(1)
    for _ in range(20):
        estado = busca.gerador_estado_aleatorio()
        assert busca.h1(estado) <= busca.h2(estado)


@pytest.mark.parametrize("tipo", list(busca.HEURISTICAS))
def test_todas_as_buscas_acham_caminho_otimo(tipo):
    inicial = (1, 2, 3, 4, 0, 5, 8, 6, 7)
    resultado = busca.buscar(tipo, inicial)
    otimo = len(busca.buscar("custo_uniforme", inicial)["caminho"])
    assert resultado["caminho"][0] == inicial
    assert resultado["caminho"][-1] == busca.META
    assert len(resultado["caminho"]) == otimo
    # cada passo é um movimento válido
    for atual, proximo in zip(resultado["caminho"], resultado["caminho"][1:]):
        assert proximo in busca.expandir(atual)


def test_manhattan_visita_menos_nodos_que_custo_uniforme():
    inicial = (1, 2, 3, 4, 0, 5, 8, 6, 7)
    uniforme = busca.buscar("custo_uniforme", inicial)
    manhattan = busca.buscar("heuristica_distancia", inicial)
    assert manhattan["total_nodos_visitados"] < uniforme["total_nodos_visitados"]


def test_estado_insoluvel():
    insoluvel = (0, 2, 1, 3, 4, 5, 6, 7, 8)  # uma única inversão: paridade diferente da meta
    assert not busca.eh_soluvel(insoluvel)
    assert busca.buscar("heuristica_distancia", insoluvel) is None


def test_gerador_sempre_soluvel():
    for _ in range(50):
        assert busca.eh_soluvel(busca.gerador_estado_aleatorio())


# ---------- N-Rainhas ----------
@pytest.mark.parametrize("n, esperado", [(1, 1), (2, 0), (3, 0), (4, 2), (6, 4), (8, 92)])
def test_n_rainhas(n, esperado):
    assert NRainhas(n).solucao() == esperado
