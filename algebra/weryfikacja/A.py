"""Weryfikacja przykładów i zadań z lekcji A (każde id z lekcji -> funkcja check_<id z _ zamiast ->)."""
from sympy import Eq, Rational, expand, nsimplify, simplify, solve, sqrt, symbols
from sympy.combinatorics import Permutation

a, b, c, x = symbols('a b c x')


def _grupa(op, check_comm=True):
    """Łączność, element neutralny, odwrotny (symbolicznie); zwraca (e, a^{-1})."""
    assert simplify(op(op(a, b), c) - op(a, op(b, c))) == 0, 'łączność'
    es = solve(Eq(op(a, x), a), x)
    assert len(es) == 1
    e = es[0]
    assert simplify(op(e, a) - a) == 0
    inv = solve(Eq(op(a, x), e), x)[0]
    assert simplify(op(inv, a) - e) == 0
    if check_comm:
        assert simplify(op(a, b) - op(b, a)) == 0
    return e, inv


def _perm(bottom):
    """Permutacja z dolnego wiersza (1-indeksowanego) -> sympy (0-indeksowana)."""
    return Permutation([v - 1 for v in bottom])


def _bottom(p):
    return [p(i) + 1 for i in range(p.size)]


def _compose(outer, inner):
    """(outer ∘ inner)(i) = outer(inner(i)) — konwencja z wykładu: τσ = τ∘σ."""
    return [outer[inner[i] - 1] for i in range(len(inner))]


def _inversions(bottom):
    return sum(1 for i in range(len(bottom)) for j in range(i + 1, len(bottom)) if bottom[i] > bottom[j])


def check_A_p1():
    e, inv = _grupa(lambda u, v: u + v - 3)
    assert e == 3 and simplify(inv - (6 - a)) == 0


def check_A_p2():
    plus = [[(i + j) % 3 for j in range(3)] for i in range(3)]
    times = [[(i * j) % 3 for j in range(3)] for i in range(3)]
    assert plus == [[0, 1, 2], [1, 2, 0], [2, 0, 1]]
    assert times == [[0, 0, 0], [0, 1, 2], [0, 2, 1]]
    assert (1 + 2) % 3 == 0 and (2 * 2) % 3 == 1


def check_A_p3():
    s, t = [2, 3, 1], [2, 1, 3]
    st, ts = _compose(s, t), _compose(t, s)
    assert st == [3, 2, 1] and ts == [1, 3, 2] and st != ts
    assert _bottom(_perm(s) ** -1) == [3, 1, 2]
    # sympy: (p*q)(i) = q(p(i)), więc σ∘τ = τ*σ
    assert _bottom(_perm(t) * _perm(s)) == st


def check_A_p4():
    s = [4, 3, 1, 2]
    assert _inversions(s) == 5 and _perm(s).signature() == -1


def check_A_p5():
    y = symbols('y', real=True)
    assert simplify(2 ** (x + y) - 2 ** x * 2 ** y) == 0
    assert 2 ** 0 + 2 ** 0 != 2 ** (0 + 0)


def check_A_p7():
    assert (2 * 2) % 4 == 0
    assert not any((2 * k) % 4 == 1 for k in range(4))


def check_A_z1():
    e, inv = _grupa(lambda u, v: u + v - 5)
    assert e == 5 and simplify(inv - (10 - a)) == 0


def check_A_z2():
    e, inv = _grupa(lambda u, v: u + v - 1)
    assert e == 1 and simplify(inv - (2 - a)) == 0
    assert inv.subs(a, 2) == 0  # 0 ∉ N = {1,2,...}
    assert all(p + q - 1 >= 1 for p in range(1, 30) for q in range(1, 30))


def check_A_z3():
    e, inv = _grupa(lambda u, v: 2 * u * v)
    assert e == Rational(1, 2) and simplify(inv - 1 / (4 * a)) == 0


def check_A_z4():
    invs = {k: next(m for m in range(1, 5) if (k * m) % 5 == 1) for k in range(1, 5)}
    assert invs == {1: 1, 2: 3, 3: 2, 4: 4}


def check_A_z5():
    s, t = [2, 5, 4, 1, 3], [3, 1, 2, 5, 4]
    st = _compose(s, t)
    assert st == [4, 2, 5, 3, 1]
    assert _bottom(_perm(s) ** -1) == [4, 1, 5, 3, 2]
    assert (_inversions(s), _inversions(t), _inversions(st)) == (6, 3, 7)
    assert (_perm(s).signature(), _perm(t).signature(), _perm(st).signature()) == (1, -1, -1)


def check_A_z6():
    y = symbols('y')
    f = lambda u: 3 * u  # noqa: E731
    assert expand(f(x + y) - f(x) - f(y)) == 0
    assert not any(3 * k == 1 for k in range(-50, 50))
    g = lambda u: u + 1  # noqa: E731
    assert g(0 + 0) != g(0) + g(0)


def check_A_z7():
    f = lambda k: (-1) ** k  # noqa: E731
    assert all(f((p + q) % 4) == f(p) * f(q) for p in range(4) for q in range(4))
    assert {f(k) for k in range(4)} == {-1, 1} and f(0) == f(2)


def check_A_z8():
    oplus = lambda u, v: u + v - 1  # noqa: E731
    odot = lambda u, v: u + v - u * v  # noqa: E731
    assert expand(odot(a, oplus(b, c)) - oplus(odot(a, b), odot(a, c))) == 0
    assert expand(odot(a, b) - odot(b, a)) == 0
    assert oplus(0, odot(0, 0)) == -1 and odot(oplus(0, 0), oplus(0, 0)) == -3


def check_A_z9():
    p, q, r, s_ = symbols('p q r s', rational=True)
    prod = expand((p + q * sqrt(2)) * (r + s_ * sqrt(2)))
    assert simplify(prod - ((p * r + 2 * q * s_) + (p * s_ + q * r) * sqrt(2))) == 0
    inv = p / (p ** 2 - 2 * q ** 2) - q / (p ** 2 - 2 * q ** 2) * sqrt(2)
    assert simplify((p + q * sqrt(2)) * inv - 1) == 0
    assert nsimplify(1 / 2) == Rational(1, 2)


def check_A_z10():
    assert (2 * 3) % 6 == 0
