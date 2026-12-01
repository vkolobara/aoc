open Base
open Stdio
open Lwt
open Cohttp_lwt_unix

  let headers = Option.map (Sys.getenv "AOC_SESSION") ~f:(fun session -> Cohttp.Header.add (Cohttp.Header.init ()) "cookie" ("session=" ^ session))

  let download_input year day = Client.get ?headers (Uri.of_string (Printf.sprintf "https://adventofcode.com/%d/day/%d/input" year day)) >>= fun (_, body) ->
    body |> Cohttp_lwt.Body.to_string >|= fun body -> body

  let write_to_file file_name body = let oc = Out_channel.create file_name in
    
    Exn.protect ~f:(fun () ->
        Out_channel.fprintf oc "%s" body;
        body
      )
      ~finally:(fun () -> Out_channel.close oc);;

  let read_from_file file_name = let ic = In_channel.create file_name in
    Exn.protect ~f:(fun () ->
        In_channel.input_all ic;
      )
      ~finally:(fun () -> In_channel.close ic);;

  let get_file_name year day = Printf.sprintf "./data/%d/%d" year day

  let get_input year day = let f_name = get_file_name year day in
      if Caml.Sys.file_exists f_name then read_from_file f_name else Lwt_main.run (download_input year day) |> write_to_file f_name
