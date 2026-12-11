# Inteligência Artificial
![License](https://img.shields.io/badge/Code%20License-MIT-blue.svg)
![inteligencia_artificial](https://img.shields.io/badge/UFSC-Inteligência%20Artificial-blue.svg)

## Conteúdos
- [Conceitos](conteudos/topico1-conceitos.pdf)
- [Busca](conteudos/topico2-busca.pdf)
  - [Resumo](#busca)
- Representação do Conhecimento
  - [Raciocínio](conteudos/topico3-representacao_de_conhecimento_e_raciocinio.pdf)
  - [Ontologia](conteudos/topico4-representacao_de_conhecimento_ontologias.pdf)
  - [Web Semântica](conteudos/topico5-representacao_de_conhecimento_web_semantica.pdf)
- Agentes
  - [Agentes e Sistemas Multiagentes](conteudos/topico6-agentes_e_sistemas_multiagentes.pdf)
  - [Sistemas Multiagentes](conteudos/topico7SistemasMultiagentes.pdf)
  - [Sistemas Multiagentes de Negociação](conteudos/topico8-sistemas_multiagentes_negociacao.pdf)
  - [Sistemas Multiagentes de Cooperação](conteudos/topico9-sistemas_multiagentes_cooperacao.pdf)


---

## Busca
- Os métodos de busca são úteis para simplificar soluções.
- São representados por grafos [ nodos (estados) + arestas (ações)]
- O resultado de uma busca retorna um **conjunto de ações** (como montar e como percorrer)
- Devido a otimização de recursos sempre é feito a montagem e percorrimento simultaneamente.

### Características
- Computável
  - solução encontrada em um tempo finito
- Otimizada
  - Sempre encontra a melhor solução
- Recursos limitados
  - Deve utilizar o mínimo de recursos necessários

### Métodos de Busca
- Amplitude (Breadth-first)
  - queue
- Profundidade (Depth-first)
  - stack


<img src="img/breadth_depth.gif" align="center" height=auto width=80%/>

<br/>
<br/>
<br/>
<br/>

### Algoritmo de Resolução
Comece com 
- 2 listas
- solução a ser encontrada
- vértices (nodos)


```python
solucao = 'n'

estado_inicial = 'a'
estado_atual = None

lista_nodos_visitados = []
fila = [] # lista_nodos_abertos
```

1. Pegue o nodo `estado_inicial`
```python
solucao = 'n'

estado_inicial = 'a'
estado_atual = 'a'

fila = ['a']
```

2. Verifique se é solução, se não for então remova da `fila` e adicione na `lista_nodos_visitados`
```python
estado_atual = 'a'

lista_nodos_visitados = []
fila = ['a']


if estado_atual == solucao:
    return True
else:
    fila.remove(estado_atual)
    lista_nodos_visitados.append(estado_atual)

    # estado_atual = 'a'
    # lista_nodos_visitados = ['a']
    # fila = []
```

3. Verifique se o `estado_atual` tem filhos, se tiver adicione na `fila`
```python
estado_atual = 'a'

lista_nodos_visitados = ['a']
fila = []


if len(filhos[estado_atual]) > 0:
    fila.append('b')
    fila.append('c')

    # estado_atual = 'a'
    # lista_nodos_visitados = ['a']
    # fila = ['b', 'c']
```

4. Pegue um novo nodo
```python
estado_atual = 'b'
```

**NOTA:** até aqui é tudo igual para os métodos de busca em largura e profundidade.

5. Verifique se é solução, se não for então remova da `fila` e adicione na `lista_nodos_visitados`
```python
estado_atual = 'b'

lista_nodos_visitados = ['a']
fila = ['b', 'c']

if estado_atual == solucao:
    return True
else:
    fila.remove(estado_atual)
    lista_nodos_visitados.append(estado_atual)
```

6. Verifique se o `estado_atual` tem filhos, se tiver adicione na `fila`
```python
estado_atual = 'b'

lista_nodos_visitados = ['a', 'b']
fila = ['c']


if len(filhos[estado_atual]) > 0:
    # largura FIFO: filhos entram no fim da fila
    fila.append('d')
    fila.append('e')
    # estado_atual = 'b'
    # lista_nodos_visitados = ['a', 'b']
    # fila = ['c', "d", "e"] 


    # profundidade LIFO: filhos entram no início da pilha
    pilha = ['c']
    pilha[0:0] = ['d', 'e']
    # estado_atual = 'b'
    # lista_nodos_visitados = ['a', 'b']
    # pilha = ['d', 'e', 'c']
```


### Largura

<img src="img/Breadth-First-Search.gif" align="center" height=auto width=100%/>

<br/>
<br/>
<br/>

### Profundidade
<img src="img/Depth-First-Search.gif" align="center" height=auto width=100%/>

---

## Como executar
Requer Python 3.8+.

```bash
pip install -r requirements.txt

# 8-puzzle (Custo Uniforme / A*)
python trabalhos/metodos_busca/busca.py

# N-Rainhas com backtracking (padrão N=8)
python trabalhos/n_queens/algoritmo_backtracking_n_queen.py 8 --imprimir

# testes
pytest
```

- Notebook de lógica fuzzy: `jupyter notebook trabalhos/fuzzy/gerenciamento_capital_trade_fuzzy.ipynb`
- Exercícios em Prolog: `swipl exercicios/exercicios_prolog/exemplo_listas.pl`
- Ontologia OWL: abra `trabalhos/owl/trabalho_02_brunocampos.owl` no [Protégé](https://protege.stanford.edu/)

---

#### Referências
- http://how2examples.com/artificial-intelligence/tree-search

---

<p  align="left">
	<br/>
	<a href="mailto:brunocampos01@gmail.com" target="_blank"><img src="https://github.com/brunocampos01/brunocampos01/blob/main/images/email.png" width="30">
	</a>
	<a href="https://stackoverflow.com/users/8329698/bruno-campos" target="_blank"><img src="https://github.com/brunocampos01/brunocampos01/blob/main/images/stackoverflow.png" width="30">
	</a>
	<a href="https://www.linkedin.com/in/brunocampos01" target="_blank"><img src="https://github.com/brunocampos01/brunocampos01/blob/main/images/linkedin.png" width="30">
	</a>
	<a href="https://github.com/brunocampos01" target="_blank"><img src="https://github.com/brunocampos01/brunocampos01/blob/main/images/github.png" width="30"></a>
	<a href="https://medium.com/@brunocampos01" target="_blank"><img src="https://github.com/brunocampos01/brunocampos01/blob/main/images/medium.png" width="30">
	</a>
    <a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png",  align="right" />
    </a>
    <br/>
</p>

