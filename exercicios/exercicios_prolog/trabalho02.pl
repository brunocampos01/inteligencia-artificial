%% Considere um programa em Prolog com as cláusulas a seguir:
%% Fatos
progenitor(maria,jose). % Maria e progenitor de José.
progenitor(joao, jose). 
progenitor(joao, ana). 
progenitor(jose, julia).
progenitor(jose, iris).
progenitor(iris, jorge).

masculino(joao). % Joao e do sexo masculino.
masculino(jose). 
masculino(jorge). 
masculino(rocky).

feminino(maria). % Maria e do sexo feminino.
feminino(ana). 
feminino(julia). 
feminino(iris).

% Regras de inferência
mae(Mae,Y) :- progenitor(Mae,Y), feminino(Mae).
pai(Pai,Y) :- progenitor(Pai,Y), masculino(Pai).

avo(X,Z) :- progenitor(X,Y), progenitor(Y,Z).

antepassado(X,Z) :- progenitor(X,Z).
antepassado(X,Z) :- progenitor(X,Y), antepassado(Y,Z).

nasceu_em(joao,porto_alegre).
nasceu_em(maria,florianopolis).

fica_em(porto_alegre,brasil). 
fica_em(florianopolis,brasil). 

patria_de(X,Y):-nasceu_em(X,Z),fica_em(Z,Y).
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% 1) Executar as consultas estudas em aula para testar o funcionamento
% outro arquivo

% 2) Escrever as cláusulas necessárias para consultar sobre o parentesco de irmãos, cunhados e sogros

% X \= Y: ninguém é irmão de si mesmo
irmao(X,Y):-pai(Z,X),pai(Z,Y),X \= Y.
irmao(X,Y):-mae(Z,X),mae(Z,Y),X \= Y.

% Só pode haver cunhados e sogros se existir uma relação entre pessoas
% add rocky
namora(iris,rocky).

% cunhado: irmão(ã) do(a) namorado(a), ou namorado(a) do(a) irmão(ã)
cunhado(X,Y) :- namora(Z,Y), irmao(X,Z).
cunhado(X,Y) :- namora(Y,Z), irmao(X,Z).
cunhado(X,Y) :- namora(Z,X), irmao(Y,Z).
cunhado(X,Y) :- namora(X,Z), irmao(Y,Z).
% cunhado(rocky,Z).
% cunhado(julia,Z).

eh_sogro(A,C) :- namora(B,C), progenitor(A,B).
eh_sogro(A,C) :- namora(C,B), progenitor(A,B).
% eh_sogro(jose,X).

% 3) Com base nas cláusulas sobre a relação de descendentes, faça as cláusulas para determinar a relação de ascendentes.
pais(P,Y) :- pai(P,Y).
pais(M,Y) :- mae(M,Y).
% pais(X,jose).

% ascendente(X,Y): X é ascendente (pai, avô, bisavô...) de Y
ascendente(X,Y) :- pais(X,Y).
ascendente(X,Y) :- pais(X,Z), ascendente(Z,Y).
% ascendente(X,jorge).
