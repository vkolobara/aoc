:- use_module(library(clpfd)).
:- use_module(library(pio)).
:- use_module(library(dcg/basics)).

:- initialization(main, main).

main :-
    phrase_from_stream(colors(Program), user_input),
    cost(r, Program, P1),
    sort_colors(Program, Sorted),
    cost(r, Sorted, P2),

    format('Part 1: ~w~n', [P1]),
    format('Part 2: ~w~n', [P2]).

distance(X, Y, D) :-
    D #>= 1, D #=< 6,
    next(X, Xn),
    ( Xn = Y, D=1
    ; D #= Dn + 1, distance(Xn, Y, Dn)
    ).

sort_colors(Program, Sorted) :-
    findall(C, (member(C, [r, v, b, g, y, o]), member(C, Program)), Sorted).

cost(_, [], 0).
cost(C, [T|Ts], D) :-
    distance(C, T, D1),
    cost(T, Ts, D2),
    D #= D1 + D2.

next(r, o).
next(o, y).
next(y, g).
next(g, b).
next(b, v).
next(v, r).

colors([C|Cs]) --> color(C), colors(Cs).
colors([]) --> blanks.

color(C) --> [Code], { char_code(C, Code) }.

