"""MDS 2.02 — starter code for the Coding Session and the Tutorial.

The tiny autodiff from Part 3 is built for you, with one gap: the
cube operation's body is left blank for Tutorial Task 2. The plain
function versions of Tutorial Tasks 1 and 3 are provided for the
finite-difference cross-checks.

Forward values are data, gradients are bookkeeping, and bookkeeping
is checked by a second route or it is not finished.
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
        # TUTORIAL TASK 2: your operation here. The forward value is
        # the value raised to the third power. Before you write the
        # backward rule, state it in words: the incoming gradient is
        # passed on scaled by three times what?
        raise NotImplementedError("cube: forward and backward are yours to write")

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


# Tutorial Task 1 as a plain function (for the cross-check):
# u = x^2 - 1, v = 2u + 4, loss = v^2 - u, at x = 3.
def task1_plain(x):
    u = x ** 2 - 1
    v = 2 * u + 4
    return v ** 2 - u


# Tutorial Task 3 as a plain function (for the cross-check):
# p = a + b, q = a * b, loss = p^2 + q, at a = 2, b = 3.
def task3_plain(a, b):
    p = a + b
    q = a * b
    return p ** 2 + q


if __name__ == "__main__":
    # The whiteboard composition from Parts 2-3:
    # a = 2x + 1, b = a^2, loss = b + 3a, at x = 1.
    x = Value(1.0)
    a = 2 * x + 1
    b = a.square()
    loss = b + 3 * a
    print(a.data, b.data, loss.data)   # expect 3.0 9.0 18.0
    loss.backward()
    print(a.grad, x.grad)              # expect 9.0 18.0
