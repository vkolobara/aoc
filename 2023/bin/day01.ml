open Core

module Solution : Aoc.Solution.Solution = struct
    type t = string

    let parse_input = String.split_lines

    let find_first_digit row = 
        String.to_list row 
        |> List.find_exn ~f:(fun c -> Char.is_digit c) 
        |> Char.get_digit_exn

    let find_last_digit row = 
        String.to_list row |>
        List.rev |> 
        List.find_exn ~f:(fun c -> Char.is_digit c) 
        |> Char.get_digit_exn

    let solve row =
        let first = find_first_digit row in
        let last = find_last_digit row in
        first*10 + last

    let patterns = [
        ("1", '1');
        ("2", '2');
        ("3", '3');
        ("4", '4');
        ("5", '5');
        ("6", '6');
        ("7", '7');
        ("8", '8');
        ("9", '9');
        ("one", '1');
        ("two", '2');
        ("three", '3');
        ("four", '4');
        ("five", '5');
        ("six", '6');
        ("seven", '7');
        ("eight", '8');
        ("nine", '9');
    ]

    let index_pattern row pattern = 
        String.substr_index row ~pattern 
        |> Option.value ~default:(Int.max_value)

    let find_first_digit2 row = 
       List.map patterns ~f:(fun (pattern, digit) -> (index_pattern row pattern, digit))
        |> List.sort ~compare:(fun (count1, _) (count2, _) -> Int.compare count1 count2)
        |> List.hd_exn
        |> Tuple.T2.get2
        |> Char.get_digit_exn

    let find_last_digit2 row =
       List.map patterns ~f:(fun (pattern, digit) -> (index_pattern (String.rev row) (String.rev pattern), digit)) 
        |> List.sort ~compare:(fun (count1, _) (count2, _) -> Int.compare count1 count2)
        |> List.hd_exn
        |> Tuple.T2.get2 
        |> Char.get_digit_exn

    let solve2 row =
        let first = find_first_digit2 row in
        let last = find_last_digit2 row in
            first*10 + last

    let part1 (data: t list) = List.sum (module Int) ~f:solve data |> Int.to_string
    let part2 (data: t list) = List.sum (module Int) ~f:solve2 data |> Int.to_string
end

let () = 
    let input = Aoc.Client.get_input 2023 1 in
    let parsed = Solution.parse_input input in
    print_endline ("Part1: " ^ Solution.part1 parsed);
    print_endline ("Part2: " ^ Solution.part2 parsed);

