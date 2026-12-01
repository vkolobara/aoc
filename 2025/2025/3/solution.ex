defmodule Aoc.Y2025.D3 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.trim()
    |> String.split("\n")
    |> Enum.map(&String.trim/1)
    |> Enum.map(&String.graphemes/1)
  end

  defp new_max(c, [h | rest]) when c >= h do
    [c | new_max(h, rest)]
  end

  defp new_max(c, [h | _] = all) when c < h do
    all
  end

  defp new_max(_, []) do
    []
  end

  defp do_row(row, max_size) do
    Enum.reverse(row)
    |> Enum.drop(max_size)
    |> Enum.reduce(
      Enum.drop(row, Enum.count(row) - max_size),
      fn c, maxes ->
        new_max(c, maxes)
      end
    )
    |> Enum.join()
    |> String.to_integer()
  end

  @impl true
  def part1(input) do
    input |> Enum.map(&do_row(&1, 2)) |> Enum.sum()
  end

  @impl true
  def part2(input) do
    input |> Enum.map(&do_row(&1, 12)) |> Enum.sum()
  end
end
