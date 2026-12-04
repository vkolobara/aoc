:- use_module(library(clpfd)).
:- use_module(library(pio)).
:- use_module(library(dcg/basics)).

:- initialization(time(main), main).

:- dynamic tree/2.

main :-
    phrase_from_stream(grid(Grid), user_input),

    retractall(tree(_, _)),
    forall(cell_at(Grid, X, Y, tree), assertz(tree(X, Y))),

    aggregate_all(count,
                  ( tree(X, Y),
                    tree(X2, Y), N is X2 - X, N > 0,
                    Y2 is Y + N,
                    tree(X, Y2),
                    tree(X2, Y2) ),
                  P1),

    aggregate_all(count,
                  ( tree(X, Y),
                    tree(X2, Y2),
                    Nx is X2 - X, Nx > 0,
                    Ny is Y2 - Y, Ny > 0,
                    X3 is X + Ny,
                    Y3 is Y-Nx,
                    X4 is X2 + Ny,
                    Y4 is Y2-Nx,
                    tree(X3, Y3),
                    tree(X4, Y4) ),
                  Rotated),
    P2 is P1 + Rotated,

    format('Part 1: ~w~n', [P1]),
    format('Part 2: ~w~n', [P2]).


cell_at(Grid, X, Y, C) :- nth0(Y, Grid, Row), nth0(X, Row, C).

grid([R|Rs]) --> row(R), !, ("\n" -> grid(Rs); {Rs = []}).
grid([]) --> [].
row([C|Cs]) --> cell(C), (row(Cs) -> []; {Cs = []}).

cell(tree) --> "#".
cell(ground) --> ".".

