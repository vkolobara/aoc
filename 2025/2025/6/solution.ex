defmodule Aoc.Y2025.D6 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.split("\n", trim: true)
    |> Enum.map(fn x -> String.split(x, "") end)
    |> Enum.zip()
    |> Enum.map(&Tuple.to_list/1)
    |> Enum.map(fn x ->
      if Enum.all?(x, fn y -> y == "" || y == " " end) do
        nil
      else
        x
      end
    end)
    |> Enum.chunk_by(&is_nil/1)
    |> Enum.filter(fn x -> x != [nil] end)
  end

  @impl true
  def part1(input) do
    input
    |> Enum.map(fn nums ->
      Enum.zip(nums)
      |> Enum.map(fn num -> Tuple.to_list(num) |> Enum.join() |> String.trim() end)
      |> Enum.reverse()
    end)
    |> Enum.map(fn [op | nums] ->
      case op do
        "*" -> Enum.reduce(nums, 1, fn x, acc -> String.to_integer(x) * acc end)
        "+" -> Enum.reduce(nums, 0, fn x, acc -> String.to_integer(x) + acc end)
      end
    end)
    |> Enum.sum()
  end

  @impl true
  def part2(input) do
    input
    |> Enum.map(fn nums ->
      Enum.map(nums, fn num -> Enum.join(num) |> String.trim() end)
    end)
    |> Enum.map(fn [first | nums] ->
      op = String.at(first, -1)
      first = String.replace(first, ["*", "+", " "], "")

      case op do
        "*" ->
          Enum.reduce(nums, String.to_integer(first), fn x, acc -> String.to_integer(x) * acc end)

        "+" ->
          Enum.reduce(nums, String.to_integer(first), fn x, acc -> String.to_integer(x) + acc end)
      end
    end)
    |> Enum.sum()
  end
end
