:- use_module(library(clpfd)).
:- use_module(library(pio)).
:- use_module(library(dcg/basics)).

:- initialization(time(main), main).

main :-
    phrase_from_stream(instructions(Instructions), user_input),

    sum_states(part1(3, Instructions), P1),
    sum_states(part2(Instructions), P2),

    format('Part 1: ~w~n', [P1]),
    format('Part 2: ~w~n', [P2]).

  sum_states(Goal, Sum) :-
    findall(S, ( call(Goal, S), S =\= 0 ), Ss),
    sort(Ss, Unique),
    sum_list(Unique, Sum).

  part1(_, _, 0).
  part1(0, _, 0).
  part1(It, Is, S) :-
    It > 0,
    NextIt is It - 1,
    part1(NextIt, Is, S0),
    member(I, Is),
    call(I, S0, S).

  
  :- table part2/2.
  part2(_, 0).
  part2(Is, S) :-
    part2(Is, S0),
    member(I, Is),
    call(I, S0, S),
    atom_length(S, L),
    L < 5.

  b_append(A, S0, S) :- S is S0*10 + A.
  b_mult(A, S0, S) :- S is A * S0.
  b_div(A, S0, S) :- S is S0 // A.
  b_repl(A, B, S0, S) :- 
    term_string(S0, S0s), 
    term_string(A, As), 
    term_string(B, Bs), 
    re_replace(As/g, Bs, S0s, Ss), 
    number_string(S, Ss).
  b_oct(S0, S) :- format(string(Str), '~8r', [S0]), number_string(S, Str).
  b_bksp(S0, S) :- S is S0 // 10.  

instruction(b_append(A)) --> "[",integer(A),"]".
instruction(b_mult(A)) --> "[*",integer(A),"]".
instruction(b_div(A)) --> "[/",integer(A),"]".
instruction(b_repl(A, B)) --> "[",integer(A),"->",integer(B),"]".
instruction(b_oct) --> "[oct]".
instruction(b_bksp) --> "[bksp]".

instructions([I|Is]) --> blanks, instruction(I), !, instructions(Is).
instructions([]) --> blanks.
