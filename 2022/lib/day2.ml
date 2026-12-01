open Base

module Solution : Solution.Solution = struct 

  let part_with_scoring (score: char -> char -> int) (acc: int) (row: string) = let parsed = String.split ~on:' ' row in
  match parsed with
  | opp::my::[]-> acc + score (Char.of_string opp) (Char.of_string my)
  | _ -> acc

  let score1 (op: char) (my: char) = let my_choice = Char.to_int my - Char.to_int 'X' in
    let opp_choice = Char.to_int op - Char.to_int 'A' in
    1 + match (my_choice - opp_choice) % 3 with
    | 1 -> my_choice + 6
    | 0 -> my_choice + 3
    | _ -> my_choice

  let part1 (data: string) = let input = String.split_lines data in
    List.fold input ~init:0 ~f:(part_with_scoring score1) |> Int.to_string

  let score2 (op: char) (my: char) = let my_choice = Char.to_int my - Char.to_int 'X' in
    let opp_choice = Char.to_int op - Char.to_int 'A' in
    my_choice * 3 + 1 + match my_choice with
    | 0 -> (opp_choice - 1) % 3
    | 1 -> opp_choice
    | _ -> (opp_choice + 1) % 3

  let part2 (data: string) = let input = String.split_lines data in
    List.fold input ~init:0 ~f:(part_with_scoring score2) |> Int.to_string
  
end