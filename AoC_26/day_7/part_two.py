import numpy as np


def build_and_solve(lines: list[str]) -> dict[str, tuple[int, int]]:
    names: list[str] = []
    for line in lines:
        for tok in line.split():
            if tok.isupper() and tok.isalpha() and tok not in names:
                names.append(tok)

    col = {name: i for i, name in enumerate(names)}
    rows: list[list[float]] = []
    rhs_x: list[float] = []
    rhs_y: list[float] = []

    for line in lines:
        parts = line.split()
        if not parts:
            continue
        target = parts[0]
        row = [0.0] * len(names)

        if len(parts) >= 4 and parts[2] == "at":
            x_val, y_val = map(int, parts[3].split(","))
            row[col[target]] = 1.0
            rows.append(row)
            rhs_x.append(float(x_val))
            rhs_y.append(float(y_val))

        elif "between" in parts and "and" in parts:
            idx = parts.index("between")
            loc1, loc2 = parts[idx + 1], parts[idx + 3]
            row[col[target]] = 1.0
            row[col[loc1]] -= 0.5
            row[col[loc2]] -= 0.5
            rows.append(row)
            rhs_x.append(0.0)
            rhs_y.append(0.0)

        elif "from" in parts:
            idx = parts.index("from")
            dx, dy = map(int, parts[idx - 1].split(","))
            src = parts[idx + 1]
            row[col[target]] = 1.0
            row[col[src]] -= 1.0
            rows.append(row)
            rhs_x.append(float(dx))
            rhs_y.append(float(dy))

    mat = np.array(rows, dtype=float)
    sol_x, _, _, _ = np.linalg.lstsq(mat, np.array(rhs_x), rcond=None)
    sol_y, _, _, _ = np.linalg.lstsq(mat, np.array(rhs_y), rcond=None)

    return {
        name: (int(round(sol_x[i])), int(round(sol_y[i])))
        for i, name in enumerate(names)
    }


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input_str = f.read()
    print(build_and_solve(input_str.split("\n"))["X"])