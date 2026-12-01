open Base

module Solution : Solution.Solution = struct 

  let common_items (acc: int) (data: string list) = 
    let c = List.map ~f:(fun x -> String.to_list x |> Set.of_list (module Char)) data |> List.reduce_exn ~f:Set.inter |> Set.choose_exn in
    acc + (Char.to_int c - Char.to_int 'a') % 58 + 1

  let part1 (data: string) = let input = String.split_lines data |> 
    List.map ~f:(fun row -> let l = String.length row / 2 in [String.prefix row l; String.suffix row l]) in
    List.fold ~init:0 ~f:common_items input |> Int.to_string

  let part2 (data: string) = let input = String.split_lines data |> List.chunks_of ~length:3 in
    List.fold ~init:0 ~f:common_items input |> Int.to_string
  
end