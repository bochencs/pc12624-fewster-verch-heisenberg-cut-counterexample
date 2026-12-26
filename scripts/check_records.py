"""Finite checks of the record group and branch matrices in Section 8."""
from itertools import product


def multiply(left, right):
    x, a = left
    y, b = right
    z = tuple((u + v) % 3 for u, v in zip(x, y))
    matrix = tuple((u + v + w) % 3 for u, v, w in zip(a, b, (r*s for r in x for s in y)))
    return z, matrix


def check_record_matrices(count):
    zero = (0,) * count, (0,) * (count**2)
    labels = [zero] + [(tuple(int(i == j) for j in range(count)), zero[1]) for i in range(count)]
    pairs = list(product(range(count+1), repeat=2))
    records = {(i,j): multiply(labels[i], labels[j]) for i,j in pairs}
    words = {ij: tuple(letter for letter in ij if letter) for ij in pairs}
    assert len(set(records.values())) == 1 + count + count**2
    size = count // 2
    selected = {records[i,j] for i in range(1, size+1) for j in range(size+1, count+1) if i <= j-size}
    for first, second in product(pairs, repeat=2):
        i, j = first
        desired_bit = int(1 <= i <= size and j > size and i <= j-size)
        for branch in (0, 1):
            desired = (words[first] == words[second]) and desired_bit == branch
            actual = (records[first] == records[second]) and (records[first] in selected) == branch
            assert actual == desired
    for x, y, z in product(labels, repeat=3):
        assert multiply(x, multiply(y, z)) == multiply(multiply(x, y), z)
    return 2*len(pairs)**2


if __name__ == '__main__':
    total = sum(check_record_matrices(m) for m in range(2, 13))
    assert (16 - 10)**2 > 4**2 * 2
    print(f'{total} branch coefficients agree for 2 through 12 nonzero labels.')

