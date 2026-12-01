defmodule Aoc.Y2025.D8 do
  use Aoc.Solution

  @impl true
  def parse(input) do
    input
    |> String.split("\n", trim: true)
    |> Enum.map(fn x ->
      String.split(x, ",") |> Enum.map(&String.to_integer/1) |> List.to_tuple()
    end)
  end

  def euclidean_distance({x1, y1, z1}, {x2, y2, z2}) do
    :math.sqrt(:math.pow(x2 - x1, 2) + :math.pow(y2 - y1, 2) + :math.pow(z2 - z1, 2))
  end

  @impl true
  def part1(input) do
    circuits =
      input
      |> Enum.with_index()
      |> Enum.flat_map(fn {x, i} ->
        for y <- Enum.drop(input, i + 1) do
          {x, y}
        end
      end)

    circuits =
      circuits
      |> Enum.map(fn {b1, b2} -> {b1, b2, euclidean_distance(b1, b2)} end)
      |> Enum.sort_by(fn {_b1, _b2, dist} -> dist end)

    circuits =
      circuits
      |> Enum.reduce_while({[], 0}, fn {b1, b2, _dist}, {circuits, count} ->
        circuit1 =
          Enum.find_index(circuits, fn circuit ->
            MapSet.member?(circuit, b1)
          end)

        circuit2 =
          Enum.find_index(circuits, fn circuit ->
            MapSet.member?(circuit, b2)
          end)

        cond do
          count == 1000 ->
            {:halt, {circuits, count}}

          circuit1 == nil and circuit2 == nil ->
            {:cont, {[MapSet.new([b1, b2]) | circuits], count + 1}}

          circuit1 == nil ->
            new_circuit = MapSet.put(Enum.at(circuits, circuit2), b1)
            {:cont, {List.replace_at(circuits, circuit2, new_circuit), count + 1}}

          circuit2 == nil ->
            new_circuit = MapSet.put(Enum.at(circuits, circuit1), b2)
            {:cont, {List.replace_at(circuits, circuit1, new_circuit), count + 1}}

          circuit1 != circuit2 ->
            circuit1_set = Enum.at(circuits, circuit1)
            circuit2_set = Enum.at(circuits, circuit2)
            merged_circuit = MapSet.union(circuit1_set, circuit2_set)

            circuits =
              circuits
              |> List.replace_at(circuit1, merged_circuit)
              |> List.delete_at(circuit2)

            {:cont, {circuits, count + 1}}

          true ->
            {:cont, {circuits, count + 1}}
        end
      end)

    {circuits, _} = circuits

    circuits
    |> Enum.map(fn c -> MapSet.size(c) end)
    |> Enum.sort(:desc)
    |> Enum.take(3)
    |> Enum.product()
  end

  @impl true
  def part2(input) do
    circuits =
      input
      |> Enum.with_index()
      |> Enum.flat_map(fn {x, i} ->
        for y <- Enum.drop(input, i + 1) do
          {x, y}
        end
      end)

    circuits =
      circuits
      |> Enum.map(fn {b1, b2} -> {b1, b2, euclidean_distance(b1, b2)} end)
      |> Enum.sort_by(fn {_b1, _b2, dist} -> dist end)

    circuits =
      circuits
      |> Enum.reduce_while({[], 0, 0}, fn {b1, b2, _dist}, {circuits, count, 0} ->
        circuit1 =
          Enum.find_index(circuits, fn circuit ->
            MapSet.member?(circuit, b1)
          end)

        circuit2 =
          Enum.find_index(circuits, fn circuit ->
            MapSet.member?(circuit, b2)
          end)

        {new_circuits, new_count} =
          cond do
            circuit1 == nil and circuit2 == nil ->
              {[MapSet.new([b1, b2]) | circuits], count + 1}

            circuit1 == nil ->
              new_circuit = MapSet.put(Enum.at(circuits, circuit2), b1)
              {List.replace_at(circuits, circuit2, new_circuit), count + 1}

            circuit2 == nil ->
              new_circuit = MapSet.put(Enum.at(circuits, circuit1), b2)
              {List.replace_at(circuits, circuit1, new_circuit), count + 1}

            circuit1 != circuit2 ->
              circuit1_set = Enum.at(circuits, circuit1)
              circuit2_set = Enum.at(circuits, circuit2)
              merged_circuit = MapSet.union(circuit1_set, circuit2_set)

              circuits =
                circuits
                |> List.replace_at(circuit1, merged_circuit)
                |> List.delete_at(circuit2)

              {circuits, count + 1}

            true ->
              {circuits, count + 1}
          end

        if new_count > 1 && length(new_circuits) == 1 do
          {x1, _, _} = b1
          {x2, _, _} = b2
          sol = x1 * x2
          {:halt, {new_circuits, new_count, sol}}
        else
          {:cont, {new_circuits, new_count, 0}}
        end
      end)

    {_, _, sol} = circuits

    sol
  end
end
