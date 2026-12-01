defmodule Aoc.Y2025.D10 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.split("\n", trim: true)
    |> Enum.map(fn row ->
      [lights, rest] = String.split(row, "]", trim: true)

      lights =
        String.slice(lights, 1..-1//1)
        |> String.graphemes()
        |> Enum.with_index()
        |> Enum.map(fn {c, i} ->
          case c do
            "." -> nil
            "#" -> i
          end
        end)
        |> Enum.filter(fn x -> !is_nil(x) end)
        |> MapSet.new()

      [buttons, joltage] = String.split(rest, "{", trim: true)
      buttons = String.split(buttons, " ", trim: true)

      buttons =
        Enum.map(buttons, fn but ->
          String.slice(but, 1..-2//1)
          |> String.split(",")
          |> Enum.map(&String.to_integer/1)
        end)

      joltage =
        String.slice(joltage, 0..-2//1)
        |> String.split(",")
        |> Enum.map(&String.to_integer/1)

      {lights, buttons, joltage}
    end)
  end

  def part1_bfs(start, desired, buttons) do
    queue = :queue.new()
    queue = :queue.in({start, 0}, queue)
    visited = MapSet.new([start])

    part1_helper(queue, visited, desired, buttons)
  end

  def part1_helper(queue, visited, desired, buttons) do
    case :queue.out(queue) do
      {:empty, _} ->
        :infinity

      {{:value, {state, depth}}, rest_queue} ->
        if state == desired do
          depth
        else
          neighbors = part1_neighbors(state, buttons)

          {new_queue, new_visited} =
            Enum.reduce(neighbors, {rest_queue, visited}, fn neighbor, {q, v} ->
              if MapSet.member?(v, neighbor) do
                {q, v}
              else
                {
                  :queue.in({neighbor, depth + 1}, q),
                  MapSet.put(v, neighbor)
                }
              end
            end)

          part1_helper(new_queue, new_visited, desired, buttons)
        end
    end
  end

  def part1_neighbors(state, buttons) do
    Enum.map(buttons, fn button ->
      Enum.reduce(button, state, fn pos, acc ->
        if MapSet.member?(acc, pos) do
          MapSet.delete(acc, pos)
        else
          MapSet.put(acc, pos)
        end
      end)
    end)
  end

  @impl true
  def part1(input) do
    res =
      input
      |> Enum.map(fn {lights, buttons, _joltage} ->
        part1_bfs(MapSet.new(), lights, buttons)
      end)

    res |> Enum.sum()
  end

  @impl true
  def part2(_input) do
    # done with sat solver externally
    16474
  end
end
