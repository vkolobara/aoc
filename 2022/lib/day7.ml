open Base

module Solution : Solution.Solution = struct 

  type file = {
    size: int;
    name: string;
  }
  
  let row_to_file (row: string) = match String.split ~on:' ' row with
    | size::name::_ when String.(<>) size "dir" -> {size=Int.of_string size;name=name}
    | _::name::_ -> {size=0;name=name}
    | _ -> raise (Failure "Shitty input")

  type command = Ls of file list | Cd of string

  let format_dir (dirs: string list) = String.concat ?sep:(Some "/") (List.rev dirs)

  let rec do_command dirs state = function
  | [] -> state
  | command::rest -> match command with
    | Ls out -> do_command dirs (Map.add_exn state ~key:(format_dir dirs) ~data:out) rest
    | Cd dir when String.equal dir ".." -> do_command (List.drop dirs 1) state rest
    | Cd dir -> do_command (dir::dirs) state rest

  let parse_command (com: string) = match String.split_lines com with
    | command::out -> if String.is_prefix ~prefix:" cd" command then Cd (List.drop (String.split ~on:' ' (String.strip command)) 1 |> List.hd_exn) else Ls (List.map out ~f:row_to_file)
    | _ -> raise (Failure "Shitty input")

  let parse_input (data: string) = let input = String.split ~on:'$' data |> List.filter ~f:(fun x -> String.is_empty x |> not) in
    List.map ~f:parse_command input


  let sum_prefix (files: file list) prefix = List.fold files ~init:0 ~f:(fun acc x -> if String.is_prefix ~prefix:prefix x.name then acc + x.size else acc)

  let get_sizes (data: string) = let input = parse_input data in
    let disk = do_command [] (Map.empty (module String)) input in
    let files = Map.mapi disk ~f:(fun ~key:key ~data:data -> List.map data ~f:(fun f -> {size=f.size;name=format_dir (f.name::key::[])})) |> Map.data |> List.concat in
    let sizes = List.filter files ~f:(fun x -> x.size = 0) |> List.map ~f:(fun x -> sum_prefix files x.name) in
    files, sizes

  let part1 (data: string) = let _, sizes = get_sizes data in
   sizes |> List.filter ~f:(fun x -> x < 100000) |> List.fold ~init:0 ~f:(+) |> Int.to_string

  let part2 (data: string) = let files, sizes = get_sizes data in
    let diff = 30000000 - 70000000 + (List.filter files ~f:(fun x -> x.size > 0) |> List.map ~f:(fun x -> x.size) |> List.fold ~init:0 ~f:(+)) in
    List.filter sizes ~f:(fun x -> x >= diff) |> List.sort ~compare:Int.ascending |> List.hd_exn |> Int.to_string
  
end