defmodule Aoc.Y2025.D1 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.trim()
    |> String.split("\n")
    |> Enum.map(fn x ->
      {inst, num} = String.split_at(x, 1)
      {inst, String.to_integer(num)}
    end)
  end

  @impl true
  def part1(input) do
    input =
      input
      |> Enum.scan(50, fn {inst, num}, pos ->
        if inst == "R" do
          Integer.mod(pos + num, 100)
        else
          Integer.mod(pos - num, 100)
        end
      end)

    input |> Enum.count(fn x -> x == 0 end)
  end

  @impl true
  def part2(input) do
    input =
      input
      |> Enum.scan({50, 0}, fn {inst, num}, {pos, _count} ->
        {new_pos, rotation} =
          if inst == "R" do
            {pos + num, num - (100 - pos)}
          else
            {pos - num,
             num -
               if pos != 0 do
                 pos
               else
                 100
               end}
          end

        rotation =
          cond do
            rotation < 0 -> 0
            rotation >= 0 -> 1 + Integer.floor_div(rotation, 100)
          end

        {Integer.mod(new_pos, 100), rotation}
      end)

    input |> Enum.map(fn {_pos, count} -> count end) |> Enum.sum()
  end
end
