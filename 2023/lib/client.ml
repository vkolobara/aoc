open Core

let base_url = "https://adventofcode.com"

let task_url year day = Printf.sprintf ("%s/%d/day/%d") base_url year day
let submit_url year day = (task_url year day) ^"/answer"
let input_url year day = (task_url year day) ^ "/input"

let open_task year day = Sys_unix.command ("xdg-open " ^ task_url year day)
let create_dir year day =  Core_unix.mkdir_p (Printf.sprintf ("data/%d/%d") year day)

let data_path year day = (Printf.sprintf ("data/%d/%d") year day)
let input_path year day = data_path year day ^ "/input"
let solution_path year day part = data_path year day ^ (Int.to_string part)

let download_input year day = Curly.get ~args:["-b"; "session=" ^ Sys.getenv_exn "SESSION_TOKEN"] (input_url year day)

let save_input year day = 
    match download_input year day with
    | Ok x -> 
        create_dir year day;
        let f = Out_channel.create ((data_path year day) ^ "/input") in
            Printf.fprintf f "%s" x.Curly.Response.body;
            Out_channel.close f
    | Error e -> Format.printf "%a" Curly.Error.pp e

let load_input year day = 
    let f = In_channel.create ((data_path year day) ^ "/input") in
        let res = Stdio.In_channel.input_all f in
            In_channel.close f;
            res
    
let input_exists year day = input_path year day |> Sys_unix.file_exists_exn

let get_input year day = 
    if not (input_exists year day) then save_input year day;
    load_input year day
