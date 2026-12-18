DISPLAYED_ROWS = (
    (1,),
    (1, 2),
    (3, 4, 3),
    (16, 20, 9, 4),
    (127, 156, 63, 16, 5),
    (1363, 1664, 648, 144, 25, 6),
    (18628, 22684, 8703, 1840, 275, 36, 7),
    (311250, 378572, 144243, 29824, 4200, 468, 49, 8),
    (6173791, 7504640, 2849400, 582640, 79775, 8316, 735, 64, 9),
)


from itertools import combinations
from functools import cache
from math import prod


def matrix_triangle(last_row, weights):
    rows = []
    for n in range(last_row + 1):
        row = tuple(
            sum(rows[n - 1][j] * rows[j][k] for j in range(k, n))
            for k in range(n)
        ) + (weights[n],)
        rows.append(row)
    return tuple(rows)


def polynomial_rows(last_row, weights):
    previous = [(1,)]
    rows = []
    evaluations = []
    for a in range(1, last_row + 2):
        current = [(weights[0] ** a,)]
        for b in range(1, a):
            left = current[b - 1] + (0,)
            above = previous[b]
            current.append(tuple(u + weights[b] * v for u, v in zip(left, above, strict=True)))
        rows.append(current[a - 1])
        evaluations.append(tuple(polynomial[0] for polynomial in current))
        current.append((0,) * a + (1,))
        previous = current
    return tuple(rows), tuple(evaluations)


def a102316_triangle(last_row):
    rows = [(1,)]
    for n in range(1, last_row + 1):
        row = [1]
        for k in range(1, n):
            row.append(row[k - 1] + (k + 1) * rows[n - 1][k])
        row.append(row[-1])
        rows.append(tuple(row))
    return tuple(rows)


def path_weight(weights, column, semilength):
    total = 0
    for up_positions in combinations(range(2 * semilength), semilength):
        if all(position <= 2 * index for index, position in enumerate(up_positions)):
            total += prod(weights[column + position - index] for index, position in enumerate(up_positions))
    return weights[column] * total


def column_expansion(weights, triangle, column):
    length = len(triangle) - column
    factors = [1] + [0] * (length - 1)
    coefficients = [0] * length
    for offset in range(length):
        diagonal = weights[column + offset]
        factors = [value - diagonal * previous for value, previous in zip(factors, [0] + factors)]
        entry = triangle[column + offset][column]
        for exponent in range(offset, length):
            coefficients[exponent] += entry * factors[exponent - offset]
    return coefficients


def kurkov_column(weights, column):
    size = len(weights) - column
    entries = [weights[column]] + [0] * (size - 1)
    for slot in range(size - 1):
        for offset in range(slot + 1, size):
            entries[offset] += weights[column + slot] * entries[offset - 1]
    return entries


def compare_columns(weights, matrix):
    for column, weight in enumerate(weights):
        expected = [weight] + [0] * (len(weights) - column - 1)
        if column_expansion(weights, matrix, column) != expected:
            raise SystemExit(f"Column generating function differs in column {column}.")
        if kurkov_column(weights, column) != [row[column] for row in matrix[column:]]:
            raise SystemExit(f"In-place recurrence differs in column {column}.")


def compare_paths(weights):
    last_row = len(weights) - 1
    matrix = matrix_triangle(last_row, weights)
    polynomial, _ = polynomial_rows(last_row, weights)
    for row_index, row in enumerate(matrix):
        paths = tuple(path_weight(weights, column, row_index - column) for column in range(row_index + 1))
        if paths != row or row != polynomial[row_index]:
            raise SystemExit(f"Weighted paths or row polynomials differ at row {row_index}.")
    compare_columns(weights, matrix)


@cache
def bacher_b(degree, value):
    if degree == 0:
        return value
    return sum(
        bacher_b(left_degree, value + 1) * bacher_b(degree - 1 - left_degree, value + left_degree + 1)
        for left_degree in range(degree)
    )


@cache
def bacher_q(row, column, value):
    if column <= 0 or column > row or row <= 0:
        return 0
    if row == 1:
        return 1
    return bacher_q(row - 1, column - 1, value) + (value + row - 1) * bacher_q(row, column + 1, value)


def compare_signed_evaluations(matrix):
    for row_index, row in enumerate(matrix):
        argument = -row_index - 1
        for column, entry in enumerate(row):
            offset = row_index - column
            signed_b = (-1) ** (offset + 1) * bacher_b(offset, argument)
            signed_q = (column + 1) * (-1) ** offset * bacher_q(offset + 1, 1, argument)
            if entry != signed_b or entry != signed_q:
                raise SystemExit(f"Signed evaluations differ at ({row_index}, {column}).")


def main():
    last_row = 30
    weights = tuple(range(1, last_row + 2))
    matrix = matrix_triangle(last_row, weights)
    polynomial, evaluations = polynomial_rows(last_row, weights)
    for n, (matrix_row, polynomial_row) in enumerate(zip(matrix, polynomial, strict=True)):
        if matrix_row != polynomial_row:
            raise SystemExit(f"Recurrences differ at row {n}.")
    if matrix[:len(DISPLAYED_ROWS)] != DISPLAYED_ROWS:
        raise SystemExit("A102086 displayed example rows do not match.")
    companion = a102316_triangle(last_row)
    if evaluations != companion:
        raise SystemExit("Polynomial evaluations do not match A102316.")
    if any(row[-1] != matrix[n][0] for n, row in enumerate(companion)):
        raise SystemExit("The A102316 diagonal and A102086 first column differ.")
    compare_columns(weights, matrix)
    compare_signed_evaluations(matrix)
    for path_weights in (tuple(range(1, 10)), (0, -2, 3, 1, -1, 0, 4, -3, 2),
                         (-2, 0, 2, -3, 0, 1, 0, 2, -1)):
        compare_paths(path_weights)
    print("Exact integer coefficients agree in rows 0–30 (496 coefficients).")
    print("All 45 displayed coefficients of A102086 revision 19 agree (rows 0–8).")
    print("A102316 agrees with P(n+1,k) at x=0 for 0≤k≤n≤30 (496 entries).")
    print("All 31 column expansions agree to their available orders through row 30.")
    print("The in-place recurrence agrees with all 496 entries through row 30.")
    print("Weighted Dyck paths agree with both row recurrences through row 8 for three weight lists.")
    print("Signed B and Q evaluations agree with all 496 entries through row 30.")


if __name__ == "__main__":
    main()
