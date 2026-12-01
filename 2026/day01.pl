main :-
  stream_lines(user_input, Numbers),

  msort(Numbers, SortedNumbers),
  clumped(SortedNumbers, Counts),

  transpose_pairs(Counts, Transposed),
  keysort(Transposed, SortedAsc),
  reverse(SortedAsc, SortedDesc),

  calculate(SortedDesc, R1),
  calculate(SortedAsc, R2),
  
  format('~w~n~w~n', [R1, R2]).

calculate([_-F, _-S, _-T | _], R) :-
  R is F * S * T.

stream_lines(In, Lines) :-
  read_string(In, _, Str),
  split_string(Str, "\n", "\n", LinesStr),
  maplist(atom_number, LinesStr, Lines).

