module type Solution = sig
    type t
    val parse_input: string -> t list

    val part1: t list -> string
    val part2: t list -> string
end
