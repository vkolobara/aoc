defmodule Aoc.Y2025.D11 do
  use Aoc.Solution
  use Memoize


  @impl true
  def parse(input) do
    input
    |> String.split("\n", trim: true)
    |> Enum.map(fn x ->
      [src, dst] = String.split(x, ": ")
      dst = String.split(dst, " ", trim: true)

      {src, dst}
    end)
  end

  defmemo paths(current, dest, _map, dac, fft) when current == dest do
    if dac and fft, do: 1, else: 0
  end

  defmemo paths(current, dest, map, dac, fft) do
    children = Map.get(map, current)
    new_dac = dac || current == "dac"
    new_fft = fft || current == "fft"

    cond do
      is_nil(children) ->
        0

      true ->
        Enum.reduce(children, 0, fn child, acc ->
          acc + paths(child, dest, map, new_dac, new_fft)
        end)
    end
  end

  @impl true
  def part1(input) do
    paths("you", "out", input |> Map.new(), true, true)
  end

  @impl true
  def part2(input) do
    paths("svr", "out", input |> Map.new(), false, false)
  end
end
