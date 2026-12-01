"""Exact Hessian calculation for the Albert norm at diagonal points."""
from itertools import combinations

import sympy as s


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    a, b, c = s.symbols('a b c')
    blocks = tuple(s.symbols(f'{name}0:8') for name in ('X', 'Y', 'Z'))
    off_diagonal = tuple(v for block in blocks for v in block)
    variables = (a, b, c, *off_diagonal)
    norm = a*b*c - sum(t*sum(v*v for v in block)
                        for t, block in zip((a, b, c), blocks))
    hessian = s.hessian(norm, variables).subs(dict.fromkeys(off_diagonal, 0))

    # The omitted octonion triple product is trilinear in these three blocks,
    # so all its second derivatives vanish at a diagonal point.
    diagonal_block = s.Matrix([[0, c, b], [c, 0, a], [b, a, 0]])
    expected = s.diag(diagonal_block, *(-2*t*s.eye(8) for t in (a, b, c)))
    require(hessian == expected, 'incorrect symbolic diagonal Hessian')
    require(diagonal_block.det() == 2*a*b*c, 'incorrect diagonal determinant')
    require(hessian.shape == (27, 27), 'incorrect Albert module dimension')

    # Check every coordinate support pattern, not just two representatives.
    # For any nonzero entries, the off-diagonal blocks have rank 8 each;
    # the 3-by-3 block has rank two (one/two entries) or three (all three).
    entries = (2, -3, s.Rational(5, 7))
    expected_ranks = {0: 0, 1: 10, 2: 18, 3: 27}
    for count in range(4):
        for support in combinations(range(3), count):
            point = {t: entries[i] if i in support else 0
                     for i, t in enumerate((a, b, c))}
            specialized = hessian.subs(point)
            rank = specialized.rank()
            require(rank == expected_ranks[count],
                    f'diagonal support {support}: unexpected rank {rank}')
            require(len(specialized.nullspace()) == 27 - rank,
                    f'diagonal support {support}: incorrect radical dimension')

    for name, point, rank in (
        ('rank-one', {a: 1, b: 0, c: 0}, 10),
        ('rank-two', {a: 1, b: 1, c: 0}, 18),
    ):
        require(hessian.subs(point).rank() == rank, f'{name}: unexpected rank')
        print(name, 'Hessian rank', rank, 'radical dimension', 27 - rank)
    print('PASS Albert Hessian rank bounds underlying the F4 norm-one reduction')


if __name__ == '__main__':
    main()
