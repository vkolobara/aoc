defmodule Aoc.Y2025.D2 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.trim()
    |> String.split(",")
    |> Enum.map(fn x -> String.split(x, "-") end)
    |> Enum.map(fn [x, y] -> {String.to_integer(x), String.to_integer(y)} end)
  end

  defp invalid_number1(num) do
    s_num = Integer.to_string(num)
    {l, r} = s_num |> String.split_at(Integer.floor_div(String.length(s_num), 2))

    if l == r do
      num
    else
      0
    end
  end

  defp invalid_range1(x) do
    invalid(x, &invalid_number1/1)
  end

  defp invalid({first, last}, f) do
    first..last
    |> Stream.map(f)
    |> Enum.sum()
  end

  @impl true
  def part1(input) do
    input |> Enum.map(&invalid_range1/1) |> Enum.sum() |> to_string
  end

  defp invalid_number2(num) when num < 10, do: 0

  defp invalid_number2(num) do
    s = Integer.to_string(num)
    len = String.length(s)

    found =
      Enum.any?(1..div(len, 2), fn pattern_len ->
        if rem(len, pattern_len) == 0 do
          String.duplicate(String.slice(s, 0, pattern_len), div(len, pattern_len)) == s
        else
          false
        end
      end)

    if found, do: num, else: 0
  end

  defp invalid_range2(x) do
    invalid(x, &invalid_number2/1)
  end

  @impl true
  def part2(input) do
    input |> Enum.map(&invalid_range2/1) |> Enum.sum() |> to_string
  end
end
