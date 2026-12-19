"""MDS 2.02 — reference solution.

Every number printed here was first computed by hand in the lessons;
this file is the second computation, checking the first. Run it and
compare line by line with Parts 2 and 3 and with the Tutorial answers
in exercise.md.
"""


class Value:
    def __init__(self, data, children=(), op=""):
        self.data = float(data)
        self.grad = 0.0
        self._backward = lambda: None
        self._prev = set(children)
        self._op = op

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), "+")

        def _backward():
            self.grad += out.grad          # addition passes it on
            other.grad += out.grad

        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), "*")

        def _backward():
            self.grad += other.data * out.grad   # scaled by the
            other.grad += self.data * out.grad   # other side

        out._backward = _backward
        return out

    def __radd__(self, other):
        return self + other

    def __rmul__(self, other):
        return self * other

    def square(self):
        out = Value(self.data ** 2, (self,), "^2")

        def _backward():
            self.grad += 2 * self.data * out.grad

        out._backward = _backward
        return out

    def cube(self):
        # Task 2's new operation: the backward rule passes the
        # incoming gradient scaled by three times the value squared.
        out = Value(self.data ** 3, (self,), "^3")

        def _backward():
            self.grad += 3 * self.data ** 2 * out.grad

        out._backward = _backward
        return out

    def backward(self):
        topo, visited = [], set()

        def build(v):
            if v not in visited:
                visited.add(v)
                for child in v._prev:
                    build(child)
                topo.append(v)

        build(self)
        self.grad = 1.0
        for v in reversed(topo):
            v._backward()


# --- Part 3: the whiteboard composition -----------------------------
# a = 2x + 1, b = a^2, loss = b + 3a, at x = 1.
x = Value(1.0)
a = 2 * x + 1
b = a.square()
loss = b + 3 * a
print(a.data, b.data, loss.data)   # 3.0 9.0 18.0 — the board
loss.backward()
print(a.grad, x.grad)              # 9.0 18.0 — the fork at a, summed


# The gradient check: the composition as a plain function.
def f(xx):
    return (2 * xx + 1) ** 2 + 3 * (2 * xx + 1)


s = 0.1
print((f(1 + s) - f(1)) / s)               # 18.4 — forward, err 0.4
print((f(1 + s) - f(1 - s)) / (2 * s))     # 18.0 — central, exact
# Central is exact here only because f is a quadratic: its third
# derivative is zero. On a general function it is merely better.


# A second graph, shaped like training: one weight, one case.
w = Value(0.5)
prediction = w * 4.0               # input 4 -> prediction 2.0
loss2 = (prediction + (-5.0)).square()   # target 5, as an addition
print(prediction.data, loss2.data)  # 2.0 9.0 — target was 5
loss2.backward()
print(w.grad)                       # -24.0 — raise w, loss falls


# --- Tutorial Task 1: the longer chain with a fork ------------------
# u = x^2 - 1, v = 2u + 4, loss = v^2 - u, at x = 3.
x1 = Value(3.0)
u = x1.square() + (-1.0)
v = 2 * u + 4
loss_t1 = v.square() + (-1.0) * u
print(u.data, v.data, loss_t1.data)  # 8.0 20.0 392.0
loss_t1.backward()
print(v.grad, u.grad, x1.grad)       # 40.0 79.0 474.0
# The fork at u collects two contributions: through v, 40 * 2 = 80;
# directly, -1. Total 79. A learner who reports 480 for x1.grad has
# dropped the direct contribution (80 * 6 = 480) — the planted error.


# --- Tutorial Task 2: the cube operation, proved --------------------
# g(x) = x^3 + 2x at x = 2: value 12, hand derivative 3x^2 + 2 = 14.
x2 = Value(2.0)
g = x2.cube() + 2 * x2
print(g.data)                        # 12.0
g.backward()
print(x2.grad)                       # 14.0


def g_plain(xx):
    return xx ** 3 + 2 * xx


h = 0.001
central = (g_plain(2 + h) - g_plain(2 - h)) / (2 * h)
print(central)                       # about 14.000001
# The agreement is approximate — about one millionth out — not exact.
# Unlike the quadratic case above, a cubic has a nonzero third
# derivative, so the central difference keeps a small error. Stating
# that size is the honesty mark.


# --- Tutorial Task 3: the branching graph ---------------------------
# p = a + b, q = a * b, loss = p^2 + q, at a = 2, b = 3.
av = Value(2.0)
bv = Value(3.0)
p = av + bv
q = av * bv
loss_t3 = p.square() + q
print(p.data, q.data, loss_t3.data)  # 5.0 6.0 31.0
loss_t3.backward()
print(av.grad, bv.grad)              # 13.0 12.0
# Each input reaches the loss by two paths. Through p each collects
# 2 * 5 * 1 = 10; through q each is priced at the OTHER input's
# value — 3 for a, 2 for b. The gradients differ because the product
# path prices each input at the other input's value.
