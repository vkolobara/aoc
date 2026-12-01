open Base

module Solution : Solution.Solution = struct 

  type range = {
    min: int;
    max: int;
  }

  let get_range (data: string) = match String.split ~on:'-' data with
    | min::max::_ -> {min=Int.of_string min; max=Int.of_string max}
    | _ -> raise (Failure "Shitty input")

  let contains_full (range1: range) (range2: range) = range1.min <= range2.min && range1.max >= range2.max
  let contains_part (range1: range) (range2: range) = range1.min <= range2.max && range1.max >= range2.min

  let ranges_contained (f: range -> range -> bool) (acc: int) (data: string) = let (range1, range2) = match String.split ~on:',' data with
    | r1::r2::_ -> (get_range r1, get_range r2)
    | _ -> raise (Failure "Shitty input") in
    if f range1 range2 || f range2 range1 then 1 + acc else acc

  let part1 (data: string) = let input = String.split_lines data in
    List.fold ~init:0 ~f:(ranges_contained contains_full) input |> Int.to_string

  let part2 (data: string) = let input = String.split_lines data in
    List.fold ~init:0 ~f:(ranges_contained contains_part) input |> Int.to_string
  
end