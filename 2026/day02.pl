main :-
    stream_lines(user_input, Program),
    calculate(Program, P1),

    maplist(with_order, Program, ProgramWithOrder),
    keysort(ProgramWithOrder, SortedWithOrderAsc),
    reverse(SortedWithOrderAsc, SortedWithOrder),
    maplist([_-V, V]>>true, SortedWithOrder, Sorted),

    calculate(Sorted, P2),

    format('~w~n', [P1]),
    format('~w~n', [P2]).

  calculate(Program, Distance) :-
    append(ProgramWithoutLast, [_], Program),
    foldl(next, [r  |ProgramWithoutLast], Program, 0, Distance).


next(CurrentColor, TargetColor, DistanceIn, Distance) :-
    ( CurrentColor == TargetColor
    -> Step is 6
    ; index(TargetColor, TargetIndex),
      index(CurrentColor, CurrentIndex),
      Step is (TargetIndex - CurrentIndex) mod 6
    ),
    Distance is DistanceIn + Step.

  with_order(Color, Order-Color) :-
    index(Color, Order).

index(o, 1).
index(y, 2).
index(g, 3).
index(b, 4).
index(v, 5).
index(r, 6).

stream_lines(In, Chars) :-
    read_line_to_string(In, Str),
    string_chars(Str, Chars).

