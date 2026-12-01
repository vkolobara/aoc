open Core

module Solution : Aoc.Solution.Solution = struct
    type bag = {red: int; green: int; blue: int}
    type t = bag list

    let parse_bag bag =
        let red_r = Re.seq [Re.group (Re.rep1 Re.digit); Re.str " red"] |> Re.compile in
        let green_r = Re.seq [Re.group (Re.rep1 Re.digit); Re.str " green"] |> Re.compile in
        let blue_r = Re.seq [Re.group (Re.rep1 Re.digit); Re.str " blue"] |> Re.compile in
        let red = Re.matches red_r bag |> List.hd |> Option.value ~default:"0 red" |> String.chop_suffix ~suffix:" red" |> Option.value ~default:"0" |> Int.of_string in
        let green = Re.matches green_r bag |> List.hd |> Option.value ~default:"0 green" |> String.chop_suffix ~suffix:" green" |> Option.value ~default:"0" |> Int.of_string in
        let blue = Re.matches blue_r bag |> List.hd |> Option.value ~default:"0 blue" |> String.chop_suffix ~suffix:" blue" |> Option.value ~default:"DEFAULT" |> Int.of_string in
            {red= red; green=green; blue = blue}
    
    let parse_row row =
        let id_r = Re.seq [Re.str "Game "; Re.group (Re.rep1 Re.digit); Re.str ": "] |> Re.compile in
        let bags = Re.replace_string id_r row ~by:"" in
            List.map (String.split bags ~on:';') ~f:(fun bag -> parse_bag bag)

    let parse_input input = input |> String.split_lines |> List.map ~f:parse_row

    let check_bags bags =
        let color_max = List.fold ~init:(0,0,0) ~f:(fun (r,g,b) {red; green; blue; _} -> (max r red,  max g green, max b blue)) bags in
        let (r,g,b) = color_max in
            r <= 12 && g <= 13 && b <= 14

    let part1 (data: t list) = 
        List.mapi data ~f:(fun i row -> (i+1, check_bags row)) 
        |> List.filter ~f:(fun (_,b) -> b) 
        |> List.sum (module Int) ~f:(fun (i, _) -> i) 
        |> Int.to_string

    let check_bags2 bags = 
        let color_sum = List.fold ~init:(0,0,0) ~f:(fun (r,g,b) {red; green; blue; _} -> (max r red,  max g green,  max b blue)) bags in
        let (r,g,b) = color_sum in
            r*g*b

    let part2 (_data: t list) = List.map _data ~f:check_bags2 
        |> List.sum (module Int) ~f:(fun x -> x) 
        |> Int.to_string
end

let () = 
    let input = Aoc.Client.get_input 2023 2 in
    let parsed = Solution.parse_input input in
    print_endline ("Part1: " ^ Solution.part1 parsed);
    print_endline ("Part2: " ^ Solution.part2 parsed);
