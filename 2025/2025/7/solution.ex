defmodule Aoc.Y2025.D7 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.split("\n", trim: true)
    |> Enum.map(&String.graphemes/1)
    |> Enum.with_index()
    |> Enum.flat_map(fn {row, y} ->
      Enum.with_index(row)
      |> Enum.map(fn {cell, x} -> {{x, y}, cell} end)
    end)
    |> Map.new()
  end

  @impl true
  def part1(input) do
    {x, _y} = Map.filter(input, fn {_k, v} -> v == "S" end) |> Map.keys() |> hd()
    max_y = input |> Map.keys() |> Enum.map(fn {_x, y} -> y end) |> Enum.max()

    beams = [x]

    res =
      Stream.unfold({beams, 0, 1}, fn {beams, count, y} ->
        cond do
          y > max_y ->
            nil

          true ->
            new_beams =
              Enum.flat_map(beams, fn x ->
                case Map.get(input, {x, y}) do
                  "^" -> [x - 1, x + 1]
                  "." -> [x]
                end
              end)

            {{beams, count, y},
             {new_beams |> Enum.sort() |> Enum.dedup(), count + length(new_beams) - length(beams),
              y + 1}}
        end
      end)
      |> Enum.to_list()
      |> Enum.take(-1)

    [{_beams, num_splits, _y}] = res

    num_splits
  end

  def p2(beam, _grid, y, max_y, memo) when y > max_y, do: {1, Map.put(memo, {beam, y}, 1)}

  def p2(beam, grid, y, max_y, memo) do
    res = Map.get(memo, {beam, y})

    if res == nil do
      split = Map.get(grid, {beam, y}) == "^"

      case split do
        true ->
          {left, memo_left} = p2(beam - 1, grid, y + 1, max_y, memo)
          {right, memo_right} = p2(beam + 1, grid, y + 1, max_y, memo_left)

          {left + right, Map.merge(memo_left, memo_right) |> Map.put({beam, y}, left + right)}

        false ->
          p2(beam, grid, y + 1, max_y, memo)
      end
    else
      {res, memo}
    end
  end

  @impl true
  def part2(input) do
    {x, _y} = Map.filter(input, fn {_k, v} -> v == "S" end) |> Map.keys() |> hd()
    max_y = input |> Map.keys() |> Enum.map(fn {_x, y} -> y end) |> Enum.max()

    {sol, _} = p2(x, input, 1, max_y, %{})
    sol
  end
end
