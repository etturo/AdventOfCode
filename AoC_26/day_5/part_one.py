class FancyMicrowave:
    def __init__(self) -> None:
        self.__actual_value: int = 0

    def appendValue(self, new_value: int) -> None:
        self.__actual_value *= 10
        self.__actual_value += new_value

    def getValue(self) -> int:
        return self.__actual_value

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


def try_every_combination(microwave: FancyMicrowave,
                          instructions: list[str]
                          ) -> set[int]:
    set_of_results: set[int] = {0}
    for first_instruction in instructions:
        for second_instruction in instructions:
            for third_instruction in instructions:
                first_instruction = first_instruction.strip("[]")
                second_instruction = second_instruction.strip("[]")
                third_instruction = third_instruction.strip("[]")
                # FIRST INSTRUCTION
                # CASE [A]
                if len(first_instruction) == 1:
                    microwave.appendValue(int(first_instruction))
                elif len(first_instruction) == 2:
                    # CASE [*A]
                    if "*" in first_instruction:
                        microwave.multiplyBy(int(first_instruction.strip("*")))
                    # CASE [/A]
                    elif "/" in first_instruction:
                        microwave.divideBy(int(first_instruction.strip("/")))
                # CASE [oct]
                elif first_instruction == "oct":
                    microwave.toOctal()
                elif len(first_instruction) == 4:
                    # CASE [A->B]
                    if "->" in first_instruction:
                        microwave.replaceDigit(
                            int(first_instruction[0]),
                            int(first_instruction[-1])
                        )
                    elif first_instruction == "bksp":
                        microwave.removeLastDigit()

                # SECOND INSTRUCTION
                # CASE [A]
                if len(second_instruction) == 1:
                    microwave.appendValue(int(second_instruction))
                elif len(second_instruction) == 2:
                    # CASE [*A]
                    if "*" in second_instruction:
                        microwave.multiplyBy(int(second_instruction.strip("*")))
                    # CASE [/A]
                    elif "/" in second_instruction:
                        microwave.divideBy(int(second_instruction.strip("/")))
                # CASE [oct]
                elif second_instruction == "oct":
                    microwave.toOctal()
                elif len(second_instruction) == 4:
                    # CASE [A->B]
                    if "->" in second_instruction:
                        microwave.replaceDigit(
                            int(second_instruction[0]),
                            int(second_instruction[-1])
                        )
                    elif second_instruction == "bksp":
                        microwave.removeLastDigit()

                # THIRD INSTRUCTION
                # CASE [A]
                if len(third_instruction) == 1:
                    microwave.appendValue(int(third_instruction))
                elif len(third_instruction) == 2:
                    # CASE [*A]
                    if "*" in third_instruction:
                        microwave.multiplyBy(int(third_instruction.strip("*")))
                    # CASE [/A]
                    elif "/" in third_instruction:
                        microwave.divideBy(int(third_instruction.strip("/")))
                # CASE [oct]
                elif third_instruction == "oct":
                    microwave.toOctal()
                elif len(third_instruction) == 4:
                    # CASE [A->B]
                    if "->" in third_instruction:
                        microwave.replaceDigit(
                            int(third_instruction[0]),
                            int(third_instruction[-1])
                        )
                    elif third_instruction == "bksp":
                        microwave.removeLastDigit()

                # STORE THE RESULT
                set_of_results.add(microwave.getValue())

                # RESETS THE MICROWAVE
                microwave.reset()

    return set_of_results


if __name__ == "__main__":
    text_input = ""
    with open("input.txt", "r") as f:
        text_input = f.read()
    instructions: list[str] = text_input.split(" ")
    microwave: FancyMicrowave = FancyMicrowave()
    every_combination = try_every_combination(microwave, instructions)
    print(every_combination)
    print(f"the result is: {sum(every_combination)}")
