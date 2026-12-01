defmodule Aoc.Y2025.D12 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input =
      input
      |> String.split("\n\n", trim: true)

    shapes = Enum.drop(input, -1)
    [regions] = Enum.take(input, -1)
    regions = String.split(regions, "\n", trim: true)

    shapes =
      Enum.map(shapes, fn shape ->
        String.split(shape, "\n", trim: true)
        |> Enum.map(fn c -> String.graphemes(c) |> Enum.count(fn s -> s == "#" end) end)
        |> Enum.sum()
      end)

    regions =
      Enum.map(regions, fn region ->
        [area, shapes] = String.split(region, ": ", trim: true)
        area = String.split(area, "x") |> Enum.map(&String.to_integer/1)
        {area, shapes |> String.split(" ", trim: true) |> Enum.map(&String.to_integer/1)}
      end)

    {shapes, regions}
  end

  @impl true
  def part1(input) do
    {shapes, regions} = input

    regions
    |> Enum.map(fn {[x, y], shape_indexes} ->
      presents = Enum.sum(shape_indexes)

      Enum.zip(shape_indexes, shapes)
      |> Enum.map(fn {count, shape} ->
        count * shape
      end)
      |> Enum.sum() <= x * y && presents <= div(x, 3) * div(y, 3)
    end)
    |> Enum.count(fn x -> x end)
  end

  @impl true
  def part2(input) do
    ""
  end
end
