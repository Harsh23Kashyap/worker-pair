from fractions import Fraction as F
from components import decode
from independent import project

fixtures = [
    (3, [(0, 1), (1, 2), (0, 2)], F(0)),
    (3, [(0, 1), (1, 2)], F(1, 3)),
    (4, [(0, 1), (1, 2), (2, 3)], F(0)),
    (4, [(0, 1), (0, 2), (0, 3)], F(1)),
    (5, [(0, 1), (1, 2), (0, 2), (3, 4)], F(0)),
    (4, [(0, 1), (1, 2), (0, 2)], F(1)),
    (1, [], F(1)),
]
for n, edges, expected in fixtures:
    for mask in range(1 << len(edges)):
        a, alpha, _ = decode(n, edges, mask)
        b, beta, _ = project(n, edges, mask)
        assert a == b and alpha == beta
    assert decode(n, edges, (1 << len(edges)) - 1)[0] == expected
print(
    "Seven hand fixtures and all their survivor submasks pass exact independent comparisons"
)
