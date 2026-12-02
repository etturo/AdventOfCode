if __name__ == "__main__":
    instructions: str = ""
    with open("input.txt", "r") as f:
        instructions = f.read()
    next_l_map = {
        "r": "o",
        "o": "y",
        "y": "g",
        "g": "b",
        "b": "v",
        "v": "r"
    }
    act_l = "r"
    walked: int = 0
    for l in instructions:
        while (True):
            walked += 1
            act_l = next_l_map[act_l]
            if act_l == l:
                break
    print(walked)