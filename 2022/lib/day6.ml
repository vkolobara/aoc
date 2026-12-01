open Base

module Solution : Solution.Solution = struct 

  let rec detect_marker (num_chars: int) (acc: int) (data: char list) = match data with 
    | elems when List.length elems >= num_chars -> if List.contains_dup (List.take elems num_chars) ~compare:Char.compare |> not then acc + num_chars else detect_marker num_chars (acc+1) (List.tl_exn elems)
    | _ -> 0

  let part1 (data: string) = detect_marker 4 0 (String.to_list data) |> Int.to_string
  let part2 (data: string) = detect_marker 14 0 (String.to_list data) |> Int.to_string
  
end