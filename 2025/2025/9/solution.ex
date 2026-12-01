defmodule Aoc.Y2025.D9 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.split("\n", trim: true)
    |> Enum.map(&String.split(&1, ","))
    |> Enum.map(&Enum.map(&1, fn x -> String.to_integer(x) end))
    |> Enum.map(&List.to_tuple/1)
  end

  defp area({x1, y1}, {x2, y2}) do
    (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
  end

  @impl true
  def part1(input) do
    pairs =
      input
      |> Enum.with_index()
      |> Enum.flat_map(fn {point1, idx1} ->
        Enum.map(Enum.drop(input, idx1 + 1), fn point2 ->
          {point1, point2}
        end)
      end)

    {p1, p2} = pairs |> Enum.max_by(fn {p1, p2} -> area(p1, p2) end)
    area(p1, p2)
  end

  def line_intersects({{ax1, ay1}, {ax2, ay2}}, {{bx1, by1}, {bx2, by2}}) do
    max(ax1, ax2) > min(bx1, bx2) && min(ax1, ax2) < max(bx1, bx2) &&
      max(ay1, ay2) > min(by1, by2) && min(ay1, ay2) < max(by1, by2)
  end

  @impl true
  def part2(input) do
    edges =
      (Enum.chunk_every(input, 2, 1, :discard) ++ [[Enum.at(input, -1), Enum.at(input, 0)]])
      |> Enum.map(&List.to_tuple/1)

    pairs =
      input
      |> Enum.with_index()
      |> Enum.flat_map(fn {point1, idx1} ->
        Enum.map(Enum.drop(input, idx1 + 1), fn point2 ->
          {point1, point2}
        end)
      end)

    {p1, p2} =
      pairs
      |> Enum.max_by(fn {p1, p2} = points ->
        case Enum.any?(edges, fn e -> line_intersects(e, points) end) do
          true -> 0
          false -> area(p1, p2)
        end
      end)

    area(p1, p2)
  end
end
