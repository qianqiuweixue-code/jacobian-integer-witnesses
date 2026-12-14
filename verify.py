"""Exact finite verification of integer collision witnesses."""
from collections import defaultdict
from itertools import combinations, product
import sys


def F(x, y, z):
    u = 1 + x*y
    return (u**3*z + y*y*u*(4+3*x*y),
            y + 3*x*u**2*z + 3*x*y*y*(4+3*x*y),
            2*x - 3*x*x*y - x**3*z)


def collisions(radius):
    fibers = defaultdict(list)
    for v in product(range(-radius, radius+1), repeat=3):
        fibers[F(*v)].append(v)
    return sorted((v, w, image) for image, fiber in fibers.items()
                  for v, w in combinations(fiber, 2))


def main():
    assert F(1, 0, 2) == F(0, 6, -142) == (2, 6, 0)
    expected = [((-2, 1, 2), (0, 1, -4), (0, 1, 0)),
                ((0, -1, -4), (2, -1, 2), (0, -1, 0))]
    for radius in (3, 4):
        pairs = collisions(radius)
        print(f'Radius {radius}: {(2*radius+1)**3} points, {len(pairs)} collision pairs')
        for pair in pairs:
            print(pair)
        assert pairs == ([] if radius == 3 else expected)
    print('Minimum joint infinity norm: 4')
    if '--symbolic' in sys.argv:
        import sympy as sp
        x, y, z = sp.symbols('x y z')
        det = sp.factor(sp.Matrix(F(x, y, z)).jacobian((x, y, z)).det())
        assert det == -2
        print('Jacobian determinant:', det)


if __name__ == '__main__':
    main()
