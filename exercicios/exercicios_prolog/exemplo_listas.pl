% INE5633-07238 (20182) - Sistemas Inteligentes
% Exemplos de programas PROLOG: Listas
%
% Os predicados seguem a ordem de argumentos da definição de cada exercício.
% first/2 e last/2 não usam os nomes de library(lists) para não conflitar.

/* 01 =====================
* Predicado: primeiro(L,P)
* Definição: L é uma lista e P é o primeiro dado de L. */
primeiro([P|_], P).


/* 02 ====================
* Predicado: segundo(L,S)
* Definição: L é uma lista e S é o segundo dado de L.*/
segundo([_|Y], S) :- primeiro(Y, S).


/* 03 ===================
* Predicado: ultimo(L,U)
* Definição: L é uma lista e U é o último dado de L.*/
ultimo([U], U).
ultimo([_|Y], U) :- Y \= [], ultimo(Y, U).


/* 04 ======================
* Predicado: penultimo(L,P)
* Definição: L é uma lista e P é o penúltimo de L.*/
penultimo([P,_], P).
penultimo([_,S,T|R], P) :- penultimo([S,T|R], P).


/* 05 ====================
* Predicado: tamanho(L,T)
* Definição: L é uma lista e T é o número de dados de L.*/
tamanho([], 0).
tamanho([_|Y], N) :- tamanho(Y, N1), N is N1 + 1.


/* 06 =====================
* Predicado: pertence(D,L)
* Definição: L é uma lista e D é um dos dados de L*/
pertence(D, [D|_]).
pertence(D, [_|Y]) :- pertence(D, Y).


/* 07 ========================
* Predicado: posicao(D,L,Pos)
* Definição: L é uma lista e Pos é a posição (iniciando com 1)
* do dado D na lista L. Pos = 0 caso dado não esteja em L.*/
posicao(_, [], 0).
posicao(D, [D|_], 1) :- !.
posicao(D, [_|T], Pos) :-
    posicao(D, T, PosAuxiliar),
    ( PosAuxiliar =:= 0 -> Pos = 0 ; Pos is PosAuxiliar + 1 ).


/* 08 ==============================
* Predicado: removidoPrimeiro(L,LR)
* Definição: L é uma lista e LR é uma lista com os mesmos dados de L, menos o primeiro.*/
removidoPrimeiro([_|Y], Y).


/* 09 ============================
* Predicado: removidoUltimo(L,LR)
* Definição: L é uma lista e LR é uma lista com os mesmos dados de L, menos o último.*/
removidoUltimo([_], []).
removidoUltimo([Y|T], [Y|T2]) :- T \= [], removidoUltimo(T, T2).


/* 10 =================================
* Predicado: substituidoUltimo(D,L,LM)
* Definição: L é uma lista e LM é uma lista com os mesmos dados de L, com exceção do último que é D.*/
substituidoUltimo(D, [_], [D]).
substituidoUltimo(D, [A|T], [A|T2]) :- T \= [], substituidoUltimo(D, T, T2).


/* 11 ==================================
* Predicado: inseridoNoInicio(D, L, LM)
* Definição: D é um dado, L é uma lista e LM é a lista L mais o dado D no início. */
inseridoNoInicio(D, L, [D|L]).


/* 12 =================================
* Predicado: inseridoNoFinal(D, L, LM)
* Definição: D é um dado, L é uma lista e LM é a lista L mais o dado D no final.*/
inseridoNoFinal(D, [], [D]).
inseridoNoFinal(D, [A|T], [A|T2]) :- inseridoNoFinal(D, T, T2).


/* 13 ====================================
* Predicado: inseridoNaPos(D, Pos, L, LM)
* Definição: D é um dado, Pos é a posição onde D deve ser inserido na lista L e LM é a lista L mais o dado D na posição Pos.*/
inseridoNaPos(D, 1, L, [D|L]).
inseridoNaPos(D, Pos, [A|T], [A|T2]) :-
    Pos > 1, PosAuxiliar is Pos - 1,
    inseridoNaPos(D, PosAuxiliar, T, T2).


/* 14 =====================================
* Predicado: removidoDaPos(L, Pos, D, LM)
* Definição: L é uma lista, Pos é a posição do dado a ser removido, D é o dado removido e LM é a lista L sem o dado removido.*/
removidoDaPos([D|T], 1, D, T).
removidoDaPos([P|T], Pos, D, [P|T2]) :-
    Pos > 1, PosAuxiliar is Pos - 1,
    removidoDaPos(T, PosAuxiliar, D, T2).


/* 15 =====================================
* Predicado: substituidoDoInicio(D, L, LM)
* Definição: D é um dado, L é uma lista e LM é a lista L com D no lugar do primeiro dado de L. */
substituidoDoInicio(D, [_|T], [D|T]).


/* 16 ====================================
* Predicado: substituidoDoFinal(D, L, LM)
* Definição: D é um dado, L é uma lista e LM é a lista L com D no lugar do último dado de L. */
substituidoDoFinal(D, L, LM) :- substituidoUltimo(D, L, LM).


/* 17 =======================================
* Predicado: substituidoDaPos(D, Pos, L, LM)
* Definição: D é um dado, Pos é a posição do dado a ser substituído, L é uma lista e LM é a lista L com D no lugar do dado de L que está na posição Pos.*/
substituidoDaPos(D, 1, [_|T], [D|T]).
substituidoDaPos(D, Pos, [P|T], [P|T2]) :-
    Pos > 1, PosAuxiliar is Pos - 1,
    substituidoDaPos(D, PosAuxiliar, T, T2).


/* 19 ========================
* Predicado: invertida(L, LM)
* Definição: L é uma lista e LM é a lista L com os dados
* invertidos (o primeiro de L será o último de LM,
* o segundo de L será o penúltimo de LM e assim por diante).*/
invertida(L, LM) :- inverte_acc(L, [], LM).
inverte_acc([], Acc, Acc).
inverte_acc([X|T], Acc, LM) :- inverte_acc(T, [X|Acc], LM).


/* 20 ========================
* Predicado: primos(L, N)
* Definição: L é uma variável que retorna uma lista e N é um inteiro.
* A lista L retorna os números primos menores que N */
e_primo(2).
e_primo(3).
e_primo(P) :- integer(P), P > 3, P mod 2 =\= 0, \+ tem_fator(P, 3).

tem_fator(N, L) :- N mod L =:= 0.
tem_fator(N, L) :- L * L < N, L2 is L + 2, tem_fator(N, L2).

primos(L, N) :- primos_de(2, N, L).
primos_de(X, N, []) :- X >= N, !.
primos_de(X, N, [X|R]) :- e_primo(X), !, Y is X + 1, primos_de(Y, N, R).
primos_de(X, N, R) :- Y is X + 1, primos_de(Y, N, R).
