"""Weryfikacja przykładów i zadań z lekcji A (każde id z lekcji -> funkcja check_<id z _ zamiast ->)."""
from sympy import Eq, simplify, solve, symbols

a, b, c, x = symbols('a b c x')


def _grupa_z_przesunieciem(k):
    """a*b = a + b + k: łączność, e, odwrotny, przemienność."""
    op = lambda u, v: u + v + k  # noqa: E731
    assert simplify(op(op(a, b), c) - op(a, op(b, c))) == 0
    e = solve(Eq(op(a, x), a), x)[0]
    assert simplify(op(e, a) - a) == 0
    inv = solve(Eq(op(a, x), e), x)[0]
    assert simplify(op(inv, a) - e) == 0
    assert simplify(op(a, b) - op(b, a)) == 0
    return e, inv


def check_A_p1():
    e, inv = _grupa_z_przesunieciem(-3)
    assert e == 3 and simplify(inv - (6 - a)) == 0


def check_A_z1():
    e, inv = _grupa_z_przesunieciem(-5)
    assert e == 5 and simplify(inv - (10 - a)) == 0


def check_A_z2():
    e, inv = _grupa_z_przesunieciem(-1)
    assert e == 1 and simplify(inv - (2 - a)) == 0
    assert inv.subs(a, 2) == 0  # 0 ∉ N = {1,2,...}
    assert all(p + q - 1 >= 1 for p in range(1, 20) for q in range(1, 20))  # działanie w N
