:- use_module(library(pio)).
:- use_module(library(dcg/basics)).

:- initialization(main, main).

main :-
    phrase_from_stream(numbers(Numbers), user_input),

    msort(Numbers, SortedNumbers),
    clumped(SortedNumbers, NumberCounts),

    transpose_pairs(NumberCounts, CountNumbers),
    pairs_values(CountNumbers, SortedAsc),
    reverse(SortedAsc, SortedDesc),

    calculate(SortedDesc, P1),
    calculate(SortedAsc, P2),

    format('Part 1: ~w~n', [P1]),
    format('Part 2: ~w~n', [P2]).

calculate([A, B, C  |_], P) :-
    P is A*B*C.

numbers([N|Ns]) --> integer(N), eol, !, numbers(Ns).
numbers([]) --> blanks.
