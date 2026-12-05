import sys

sys.setrecursionlimit(10**6)


class FancyMicrowave:
    def __init__(self) -> None:
        self.__actual_value: int = 0

    def appendValue(self, new_value: int) -> None:
        self.__actual_value *= 10
        self.__actual_value += new_value

    def getValue(self) -> int:
        return self.__actual_value

    def setValue(self, v: int) -> None:
        self.__actual_value = v

    def multiplyBy(self, multiplier: int) -> None:
        self.__actual_value *= multiplier

    def divideBy(self, denominator: int) -> None:
        self.__actual_value //= denominator

    def replaceDigit(self, a: int, b: int) -> None:
        c_a = str(a)
        c_b = str(b)
        str_v = str(self.__actual_value)
        str_v = str_v.replace(c_a, c_b)
        self.__actual_value = int(str_v)

    def toOctal(self) -> None:
        self.__actual_value = int(oct(self.__actual_value)[2:])

    def removeLastDigit(self) -> None:
        self.__actual_value //= 10

    def reset(self) -> None:
        self.__actual_value = 0

    def apply(self, instruction: str) -> None:
        inst = instruction.strip("[]")
        if inst.isdigit():
            self.appendValue(int(inst))
        elif inst.startswith("*"):
            self.multiplyBy(int(inst[1:]))
        elif inst.startswith("/"):
            self.divideBy(int(inst[1:]))
        elif inst == "oct":
            self.toOctal()
        elif "->" in inst:
            a, b = inst.split("->")
            self.replaceDigit(int(a), int(b))
        elif inst == "bksp":
            self.removeLastDigit()

set_of_results: set[int] = {0}

def try_every_combination(microwave: FancyMicrowave,
                          instructions: list[str],
                          current_value: int = 0,
                          visited: set[int] | None = None,
                        ) -> set[int]:
    if visited is None:
        visited = {0}

    for instruction in instructions:
        microwave.setValue(current_value)
        microwave.apply(instruction)
        next_value = microwave.getValue()

        if next_value > 9999:
            continue

        if next_value not in visited:
            visited.add(next_value)
            try_every_combination(microwave, instructions, next_value, visited)

    return visited


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        text_input = f.read()
    instructions: list[str] = text_input.split()
    microwave: FancyMicrowave = FancyMicrowave()
    every_combination = try_every_combination(microwave, instructions)
    print(f"the result is: {sum(every_combination)}")
