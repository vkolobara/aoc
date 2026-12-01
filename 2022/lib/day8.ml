open Base

module Solution : Solution.Solution = struct 

  let parse_input (data: string) = let lines = String.split_lines data |> List.to_array in
  let cols = Array.get lines 0 |> String.length in
  let rows = Array.length lines in
  let trees = Array.create ~len:(cols*rows) 0 in
  Array.iteri lines ~f:(fun row_index row -> String.iteri row ~f:(fun col_index tree -> Array.set trees (row_index * cols + col_index) (String.of_char tree |> Int.of_string)));
  trees, cols, rows

  let get_row_col (index: int) (cols: int) = index / cols, index % cols

  let check_direction (index:int) (rows: int) (cols: int) (trees:int array) = let (row, col) = get_row_col index cols in
    Array.foldi trees ~init:0 ~f:(fun i acc tree -> let (t_row, t_col) = get_row_col i cols in if row = 0 || col = 0 || ((t_row = row ||  )) then 1 else acc )

  let part1 (data: string) = let (trees, cols, rows) = parse_input data in

  (* Array.mapi trees ~f:(fun tree -> ) *)

  "1"

  let part2 (data: string) = "2"
  
end