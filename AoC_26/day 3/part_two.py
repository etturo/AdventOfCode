def in_bounds(px: int, py: int, width: int, height: int) -> bool:
    return 0 <= px < width and 0 <= py < height


def is_valid_square(
    matrix: list[str],
    corners: list[tuple[int, int]],
    width: int,
    height: int,
) -> bool:
    for px, py in corners:
        if not in_bounds(px, py, width, height):
            return False
        if matrix[py][px] != "#":
            return False
    return True


def find_all_the_rotated_sub_squares(
    matrix: list[str],
    pos: tuple[int, int],
    width: int,
    height: int,
) -> set[frozenset[tuple[int, int]]]:
    final_set: set[frozenset[tuple[int, int]]] = set()
    x, y = pos
    for dx in range(width + 1):
        for dy in range(height + 1):
            if dx == 0 and dy == 0:
                continue
            corners = [
                (x, y),
                (x + dx, y + dy),
                (x + dx - dy, y + dy + dx),
                (x - dy, y + dx),
            ]
            if is_valid_square(matrix, corners, width, height):
                final_set.add(frozenset(corners))
    return final_set


if __name__ == "__main__":
    input_str: str = ""
    with open("input.txt", "r") as f:
        input_str = f.read().strip()
    input_mat = input_str.split()
    width: int = len(input_mat[0])
    height: int = len(input_mat)
    total_corners: set[frozenset[tuple[int, int]]] = set()
    for y in range(height):
        for x in range(width):
            if input_mat[y][x] != "#":
                continue
            print(x, y)
            total_corners.update(
                find_all_the_rotated_sub_squares(input_mat, (x, y), width, height)
            )
    print("result: " + str(len(total_corners)))