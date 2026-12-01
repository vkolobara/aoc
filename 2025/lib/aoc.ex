defmodule Aoc do
  defp token() do
    System.get_env("aoc_token")
  end

  defp get_data(year, day) do
    path = Path.join([File.cwd!(), year, day, "input.txt"])

    if !File.exists?(path) do
      url = "https://adventofcode.com/#{year}/day/#{day}"
      req = Req.new(base_url: url)
      resp = Req.get!(req, url: "/input", headers: [{"Cookie", "session=#{token()}"}])

      if resp.status != 200 do
        raise resp.body
      end

      File.write!(path, resp.body)
    end

    File.read!(path)
  end

  defp create_files(year, day) do
    dir = Path.join([File.cwd!(), year, day])

    case File.exists?(dir) do
      true ->
        :ok

      false ->
        File.mkdir_p!(dir)

        File.write!(Path.join(dir, "solution.ex"), """
        defmodule Aoc.Y#{year}.D#{day} do
          use Aoc.Solution

          @impl true
          def parse(input) do 
            input
          end

          @impl true
          def part1(input) do
            ""
          end

          @impl true
          def part2(input) do
            ""
          end

        end
        """)
    end
  end

  defp center(str, width) do
    pad_length = max(0, width - String.length(str))
    left_pad = div(pad_length, 2)
    right_pad = pad_length - left_pad
    String.duplicate(" ", left_pad) <> str <> String.duplicate(" ", right_pad)
  end

  defp run(year, day, data, do_benchmark) do
    p = Path.join([File.cwd!(), year, day, "solution.ex"])

    [module | _] = Code.require_file(p)
    {module, _a} = module

    apply(module, String.to_atom("run"), [data, do_benchmark])
  end

  def main(args) do
    {opts, _word, _} = 
    args |> OptionParser.parse(switches: [year: :integer, day: :integer, test: :boolean, benchmark: :boolean])

    year =  case opts[:year] do
      nil -> "#{Date.utc_today().year}"
      y -> to_string(y)
    end

    day = case opts[:day] do
      nil -> "#{Date.utc_today().day}"
      d -> Integer.to_string(d)
    end

    create_files(year, day)

    input = case opts[:test] do
      nil -> get_data(year, day)
      _ -> IO.read(:stdio, :eof)
    end

    do_benchmark = case opts[:benchmark] do
      nil -> false
      _ -> true
    end

    {p1, p2} = run(year, day, input, do_benchmark)

    title = "Advent of Code #{year} - Day #{day}"
    p1_str = "Part 1: #{p1}"
    p2_str = "Part 2: #{p2}"
    width = Enum.max([String.length(title), String.length(p1_str), String.length(p2_str)]) + 4

    IO.puts("+" <> String.duplicate("-", width) <> "+")
    IO.puts("|" <> center(" #{title} ", width) <> "|")
    IO.puts("+" <> String.duplicate("-", width) <> "+")
    IO.puts("|" <> String.pad_trailing(" #{p1_str}", width - 1) <> " |")
    IO.puts("|" <> String.pad_trailing(" #{p2_str}", width - 1) <> " |")
    IO.puts("+" <> String.duplicate("-", width) <> "+")
  end
end
