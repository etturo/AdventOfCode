def find_all_the_sub_squares(matrix: list[str], pos: tuple[int, int], width: int, height: int) -> int:
    actual_square_size: int = 1
    n_squares: int = 0
    x: int = pos[0]
    y: int = pos[1]
    while(pos[0] + actual_square_size < width and pos[1] + actual_square_size < height):
        if (matrix[y][x] != "#"):
            ...
        elif (matrix[y+actual_square_size][x] != "#"):
            ...
        elif (matrix[y][x+actual_square_size] != "#"):
            ...
        elif (matrix[y+actual_square_size][x+actual_square_size] != "#"):
            ...
        else:
            n_squares += 1
        actual_square_size += 1
    return n_squares


if __name__ == "__main__":
    input_str: str = ""
    with open("input.txt", "r") as f:
        input_str = f.read().strip()
    input_mat = input_str.split()
    width: int = len(input_mat[0])
    height: int = len(input_mat)
    n_squares: int = 0
    for y in range(height):
        for x in range(width):
            n_squares += find_all_the_sub_squares(input_mat, (x, y), width, height)
    print("result: " + str(n_squares))