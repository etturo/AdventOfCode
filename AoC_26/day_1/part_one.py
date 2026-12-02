if __name__ == "__main__":
    with open("input.txt", "r") as f:
        text_input: str = f.read()
    input_list: list[int] = []
    for s in text_input.split():
        input_list.append(int(s))
    heat_map: dict[int, int] = {}
    for n in input_list:
        if n in heat_map:
            heat_map[n] += 1
        else:
            heat_map[n] = 1
    first_v = max(heat_map, key=heat_map.get)
    heat_map[first_v] = 0
    second_v = max(heat_map, key=heat_map.get)
    heat_map[second_v] = 0
    third_v = max(heat_map, key=heat_map.get)
    print(first_v * second_v * third_v)