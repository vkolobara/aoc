open Base

module Solution : Solution.Solution = struct 

  type move = {
    src: int;
    dst: int;
    amount: int;
  }

  let parse_move (row: string) = Caml.Scanf.sscanf row "move %d from %d to %d" (fun amount src  dst-> {src=src-1;dst=dst-1;amount=amount})

  let parse_input (input: string list) = 
    let stacks = List.take_while ~f:(fun x -> String.is_prefix ~prefix:" 1" x |> not) input
     |> List.map ~f:(fun row -> String.to_list row |> List.chunks_of ~length:4 |> List.map ~f:(fun crate -> String.of_char_list crate |> String.strip)) 
     |> List.transpose_exn
     |> List.map ~f:(fun stack -> List.filter ~f:(fun crate -> String.is_empty crate |> not) stack) |> List.to_array  in
    let moves = List.drop_while ~f:(fun row -> String.is_prefix ~prefix:"move" row |> not) input |> List.map ~f:(parse_move) in
    stacks, moves

  let move_crates (f: string list -> string list) (acc: string list array) (move: move) = let src = Array.get acc move.src in
    let dst = Array.get acc move.dst in
    Array.set acc move.dst (List.append (List.take src move.amount |> f ) (dst));
    Array.set acc move.src (List.drop src move.amount);
    acc

  let part1 (data: string) = let input = String.split_lines data in
    let (stacks, moves) = parse_input input in 
    List.fold ~init:stacks ~f:(move_crates List.rev) moves |> Array.map ~f:(fun stack -> String.get (List.hd_exn stack) 1) |> Array.to_list |> String.of_char_list

  let part2 (data: string) = let input = String.split_lines data in
    let (stacks, moves) = parse_input input in 
    List.fold ~init:stacks ~f:(move_crates List.to_list) moves |> Array.map ~f:(fun stack -> String.get (List.hd_exn stack) 1) |> Array.to_list |> String.of_char_list
  
end