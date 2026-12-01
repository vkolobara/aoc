defmodule Aoc.Y2025.D5 do
  use Aoc.Solution

  defp merge_intervals([{s1, e1}, {s2, e2} | rest]) when s1 == s2 do
    merge_intervals([{s1, max(e1, e2)} | rest])
  end

  defp merge_intervals([{s1, e1}, {s2, e2} | rest]) when e1 >= s2 do
    merge_intervals([{s1, max(e1, e2)} | rest])
  end

  defp merge_intervals([{s1, e1}, {s2, e2} | rest]) when e1 == e2 do
    merge_intervals([{min(s1, s2), e1} | rest])
  end

  defp merge_intervals([h | rest]) do
    [h | merge_intervals(rest)]
  end

  defp merge_intervals([]), do: []

  @impl true
  def parse(input) do
    [ranges, ingredients] = input |> String.trim() |> String.split("\n\n")

    ranges =
      ranges
      |> String.split("\n")
      |> Enum.map(fn x ->
        [r_start, r_end] = String.split(x, "-")
        {String.to_integer(r_start), String.to_integer(r_end)}
      end)
      |> Enum.sort_by(fn {s, e} -> {s, -e} end)
      |> merge_intervals()

    ingredients = ingredients |> String.split("\n") |> Enum.map(&String.to_integer/1)

    {ranges, ingredients}
  end

  defp binary_search(ranges, ingredient),
    do: binary_search(ranges, ingredient, 0, tuple_size(ranges) - 1)

  defp binary_search(_ranges, _ingredient, low, high) when low > high, do: false

  defp binary_search(ranges, ingredient, low, high) do
    mid = div(high + low, 2)
    {r_start, r_end} = elem(ranges, mid)

    cond do
      ingredient < r_start -> binary_search(ranges, ingredient, low, mid - 1)
      ingredient > r_end -> binary_search(ranges, ingredient, mid + 1, high)
      true -> true
    end
  end

  @impl true
  def part1(input) do
    {ranges, ingredients} = input

    Enum.map(ingredients, fn x ->
      binary_search(ranges |> List.to_tuple(), x)
    end)
    |> Enum.count(fn x -> x end)
  end

  @impl true
  def part2(input) do
    {ranges, _} = input
    ranges |> Enum.map(fn {s, e} -> e - s + 1 end) |> Enum.sum()
  end
end
