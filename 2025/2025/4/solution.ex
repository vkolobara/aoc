defmodule Aoc.Y2025.D4 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input = String.trim(input)
    [row1 | _] = rows = String.split(input, "\n")
    n_cols = String.length(row1)

    grid =
      rows
      |> Enum.map(&String.graphemes/1)
      |> Enum.with_index()
      |> Enum.reduce(%{}, fn {cols, r}, acc ->
        Enum.with_index(cols)
        |> Enum.reduce(acc, fn {cell, c}, acc2 ->
          Map.put(acc2, {r, c}, cell)
        end)
      end)

    %{cols: n_cols, rows: length(rows), grid: grid}
  end

  defp bounded_neighbors(index, rows, cols) do
    {r, c} = index

    deltas = [
      {-1, -1},
      {-1, 0},
      {-1, 1},
      {0, -1},
      {0, 1},
      {1, -1},
      {1, 0},
      {1, 1}
    ]

    deltas
    |> Enum.map(fn {dr, dc} -> {r + dr, c + dc} end)
    |> Enum.filter(fn {nr, nc} ->
      nr >= 0 and nr < rows and nc >= 0 and nc < cols
    end)
  end

  defp draw(grid, rows, cols) do
    for r <- 0..(rows - 1) do
      for c <- 0..(cols - 1) do
        Map.get(grid, {r, c})
      end
      |> Enum.join()
    end
    |> Enum.join("\n")
  end

  defp accessible(grid, {index, el}, rows, cols) do
    neighbors = bounded_neighbors(index, rows, cols)

    count =
      neighbors
      |> Enum.map(fn index -> Map.get(grid, index) == "@" end)
      |> Enum.count(fn x -> x end)

    count < 4 && el == "@"
  end

  @impl true
  def part1(%{rows: rows, cols: cols, grid: grid}) do
    grid
    |> Enum.reduce(0, fn cell, acc ->
      if accessible(grid, cell, rows, cols) do
        1 + acc
      else
        acc
      end
    end)
  end

  @impl true
  def part2(%{rows: rows, cols: cols, grid: grid}) do
    [{count, _}] =
      Stream.unfold({0, grid}, fn {acc, grid} ->
        count = part1(%{grid: grid, rows: rows, cols: cols})

        # IO.puts(draw(grid, rows, cols))
        # IO.ANSI.cursor_up(cols) |> IO.write

        new_grid =
          grid
          |> Map.new(fn {index, el} = cell ->
            if accessible(grid, cell, rows, cols) do
              {index, "."}
            else
              {index, el}
            end
          end)

        if count == 0 do
          nil
        else
          {{acc+count, grid}, {count + acc, new_grid}}
        end
      end)
      |> Enum.to_list()
      |> Enum.take(-1)

    count
  end
end
