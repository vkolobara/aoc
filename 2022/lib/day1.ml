open Base

module Solution : Solution.Solution = struct 

  type state = {
    max: int;
    sum: int;
  }

  let _part1 (acc: state) (data: string) =
    if String.is_empty data
    then 
      {max = Int.max acc.sum acc.max; sum = 0}
    else 
      {max = acc.max; sum = acc.sum + Int.of_string data}

  let part1 (data: string) = let input = String.split_lines data in
    (List.fold ~init:{max=0;sum=0;} ~f:_part1 input).max |> Int.to_string

  type state2 = {
    max: int list;
    sum: int;
  }

  let _part2 (acc: state2) (data: string) =
      if String.is_empty data
      then 
        {max = List.append acc.max [acc.sum]; sum = 0}
      else
        {max = acc.max; sum = acc.sum + Int.of_string data}

  let part2 (data: string) = let input = String.split_lines data in
    let maximums = (List.fold ~init:{max=[];sum=0;} ~f:_part2 input).max |> List.sort ~compare:Int.descending in
    List.take maximums 3 |> List.fold ~init:0 ~f:(+) |> Int.to_string
  
end