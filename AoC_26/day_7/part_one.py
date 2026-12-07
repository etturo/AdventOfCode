from dataclasses import dataclass


@dataclass(kw_only=True)
class Instruction:
    location_name: str


@dataclass(kw_only=True)
class Instruction_AT(Instruction):
    coordinates: tuple[int, int]


@dataclass(kw_only=True)
class Instruction_BETWEEN(Instruction):
    location_1: str
    location_2: str


@dataclass(kw_only=True)
class Instruction_FROM(Instruction):
    distance: tuple[int, int]
    location_from: str


class Parser:
    def __init__(self) -> None:
        self.__instructions: list[Instruction] = []
        self.__by_name: dict[str, Instruction] = {}
        self.__locations: dict[str, tuple[int, int]] = {}

    @property
    def locations(self) -> dict[str, tuple[int, int]]:
        return self.__locations

    def _add_instruction(self, inst: Instruction) -> None:
        self.__instructions.append(inst)
        self.__by_name[inst.location_name] = inst

    def _parse_at(self, instruction: str) -> None:
        parts = instruction.split(" ")
        instruction_name = parts[0]
        coordinates = (
            int(parts[3].split(",")[0]),
            int(parts[3].split(",")[1]),
        )
        self._add_instruction(
            Instruction_AT(
                location_name=instruction_name,
                coordinates=coordinates,
            )
        )

    def _parse_from(self, instruction: str) -> None:
        parts = instruction.split(" ")
        instruction_name = parts[0]
        distance = (
            int(parts[2].split(",")[0]),
            int(parts[2].split(",")[1]),
        )
        location_from = parts[4]
        self._add_instruction(
            Instruction_FROM(
                location_name=instruction_name,
                distance=distance,
                location_from=location_from,
            )
        )

    def _parse_between(self, instruction: str) -> None:
        parts = instruction.split(" ")
        instruction_name = parts[0]
        location_1 = parts[3]
        location_2 = parts[5]
        self._add_instruction(
            Instruction_BETWEEN(
                location_name=instruction_name,
                location_1=location_1,
                location_2=location_2,
            )
        )

    def parse(self, input_str: str) -> None:
        for line in input_str.splitlines():
            if not line.strip():
                continue
            parts = line.split(" ")
            if "at" in parts:
                self._parse_at(line)
            elif "between" in parts:
                self._parse_between(line)
            elif "from" in parts:
                self._parse_from(line)

    def _solve_from(self, instruction: Instruction_FROM, visiting: set[str]) -> tuple[int, int]:
        base = self._solve_name(instruction.location_from, visiting)
        coordinates = (
            base[0] + instruction.distance[0],
            base[1] + instruction.distance[1],
        )
        self.__locations[instruction.location_name] = coordinates
        return coordinates

    def _solve_between(self, instruction: Instruction_BETWEEN, visiting: set[str]) -> tuple[int, int]:
        loc1 = self._solve_name(instruction.location_1, visiting)
        loc2 = self._solve_name(instruction.location_2, visiting)
        coord_x = (loc1[0] + loc2[0]) // 2
        coord_y = (loc1[1] + loc2[1]) // 2
        coordinates = (coord_x, coord_y)
        self.__locations[instruction.location_name] = coordinates
        return coordinates

    def _solve_name(self, name: str, visiting: set[str]) -> tuple[int, int]:
        if name in self.__locations:
            return self.__locations[name]
        if name not in self.__by_name:
            raise KeyError(f"Missing definition for location '{name}' (chain: {list(visiting)})")
        if name in visiting:
            raise ValueError(f"Cycle detected for {name}")
        visiting.add(name)
        inst = self.__by_name[name]
        if isinstance(inst, Instruction_AT):
            result = inst.coordinates
            self.__locations[name] = result
        elif isinstance(inst, Instruction_FROM):
            result = self._solve_from(inst, visiting)
        elif isinstance(inst, Instruction_BETWEEN):
            result = self._solve_between(inst, visiting)
        else:
            raise TypeError(f"Unsupported instruction: {type(inst)}")
        visiting.remove(name)
        return result

    def resolve(self, target: str = "SHOVEL") -> tuple[int, int] | None:
        for instruction in self.__instructions:
            if isinstance(instruction, Instruction_AT):
                self.__locations[instruction.location_name] = instruction.coordinates
        if target not in self.__by_name and target not in self.__locations:
            return None
        return self._solve_name(target, set())


if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as f:
        input_txt = f.read()
    parsers = Parser()
    parsers.parse(input_txt)
    print(parsers.resolve())