open Base
open Stdio

let solutions = Map.of_alist_exn (module String) [
  "day1", (module Aoc.Day1.Solution : Aoc.Solution.Solution);
  "day2", (module Aoc.Day2.Solution : Aoc.Solution.Solution);
  "day3", (module Aoc.Day3.Solution : Aoc.Solution.Solution);
  "day4", (module Aoc.Day4.Solution : Aoc.Solution.Solution);
  "day5", (module Aoc.Day5.Solution : Aoc.Solution.Solution);
  "day6", (module Aoc.Day6.Solution : Aoc.Solution.Solution);
  "day7", (module Aoc.Day7.Solution : Aoc.Solution.Solution);
  "day8", (module Aoc.Day8.Solution : Aoc.Solution.Solution);
]

let day_param =
  let open Core.Command.Param in 
    anon ("day" %: string)

let command = Core.Command.basic
  ~summary:"AOC solutions"
  (Core.Command.Param.map day_param ~f:(fun day () -> 
    let input = Aoc.Adventofcode.get_input 2022 (Int.of_string day) in
      match Map.find solutions ("day" ^ day) with
      | Some (module Solution) ->
          print_endline (Solution.part1 input);
          print_endline (Solution.part2 input);
      | None -> print_endline "day not implemented"
    ))

let () = Command_unix.run command

