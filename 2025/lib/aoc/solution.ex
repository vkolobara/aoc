defmodule Aoc.Solution do
  @callback part1(input :: any) :: String.t()
  @callback part2(input :: any) :: String.t()

  @callback parse(input :: String.t()) :: input :: any

  defmacro __using__(_opts) do
    quote do
      @behaviour Aoc.Solution
      def part1(_input), do: ""
      def part2(_input), do: ""

      def parse(input), do: input

      defoverridable part1: 1, part2: 1, parse: 1

      def run(input, do_benchmark \\ false) do
        if do_benchmark do
          Benchee.run(
            %{
              "part1" => fn -> part1(parse(input)) end,
              "part2" => fn -> part2(parse(input)) end
            },
            memory_time: 2,
            reduction_time: 2
          )
        end

        input = parse(input)
        {part1(input), part2(input)}
      end
    end
  end
end
