def is_code_correct(code: list[str]) -> bool:
    print(code)
    for subcode in code:
        subcode = subcode.replace("?", "")
        if not subcode:
            continue
        prev_l = subcode[0]
        for l in subcode[1:]:
            if l != prev_l:
                return False
            prev_l = l
    return True

def substr_index(s: str, index: int) -> list[str]:
    i: int = 0
    j: int = 0
    substrs = []
    while(j < index):
        substrs.append("")
        while (i < len(s)):
            if (i % index) == j:
                substrs[j] += s[i]
            i += 1
        j += 1
        i = j
    return substrs

def instruction_per_code(code: str) -> int:
    output: list[str] = [code]
    index_size = 2
    while(not is_code_correct(output)):
        output = substr_index(code, index_size)
        print(output)
        index_size += 1
    print(output)
    return len(output)

if __name__ == "__main__":
    text_input: str = ""
    with open("input.txt", "r") as f:
        text_input = f.read()
    codes: list[str] = text_input.split()
    instructions: int = 0
    for code in codes:
        instructions += instruction_per_code(code)
    print(f"Number of instructions required: {instructions}")
