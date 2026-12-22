import numpy as np  # only for the finite-difference referee below

# ---- The tiny autodiff, extended (from MDS 2.02) ----------------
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
            self.grad += out.grad
            other.grad += out.grad
        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), "*")
        def _backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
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

    def relu(self):
        # THE FIX: the starter passed the gradient through even
        # for negative inputs. The true local rate there is 0.
        out = Value(self.data if self.data > 0 else 0.0,
                    (self,), "relu")
        def _backward():
            self.grad += out.grad if self.data > 0 else 0.0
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

# ---- Gradient check: every operation, both regions ------------
def check(name, autodiff_grad, plain, x, step=0.001):
    central = (plain(x + step) - plain(x - step)) / (2 * step)
    print(name, "at", x, ": autodiff", autodiff_grad,
          " central", round(central, 6))

x = Value(-2.0); x.relu().backward()
check("relu", x.grad, lambda t: max(0.0, t), -2.0)   # 0 vs 0
x = Value(2.0); x.relu().backward()
check("relu", x.grad, lambda t: max(0.0, t), 2.0)    # 1 vs 1
x = Value(3.0); x.square().backward()
check("square", x.grad, lambda t: t * t, 3.0)        # 6 vs 6

# ---- The provided problem: six fictional pairs, a parabola ----
DATA = [(-1.0, 1.0), (-0.6, 0.36), (-0.2, 0.04),
        (0.2, 0.04), (0.6, 0.36), (1.0, 1.0)]
w1 = [Value(1.0), Value(-1.0), Value(0.5)]
b1 = [Value(0.0), Value(0.0), Value(-0.5)]
w2 = [Value(0.5), Value(0.5), Value(1.0)]
b2 = Value(0.0)
params = w1 + b1 + w2 + [b2]
velocity = [0.0] * len(params)

def mean_loss():
    total = None
    for xv, yv in DATA:
        pred = b2
        for j in range(3):
            pred = pred + (w1[j] * xv + b1[j]).relu() * w2[j]
        err = pred + (-yv)
        total = err.square() if total is None else total + err.square()
    return total * (1.0 / len(DATA))

# ---- Gradient descent with momentum: step 0.05, momentum 0.9 --
for epoch in range(301):
    for p in params:
        p.grad = 0.0
    loss = mean_loss()
    if epoch in (0, 25, 50, 100, 200, 300):
        print("epoch", epoch, "loss", round(loss.data, 6))
    if epoch == 300:
        break
    loss.backward()
    for i, p in enumerate(params):
        velocity[i] = 0.9 * velocity[i] - 0.05 * p.grad
        p.data += velocity[i]

for xv, yv in DATA:
    pred = b2.data + sum(
        max(0.0, w1[j].data * xv + b1[j].data) * w2[j].data
        for j in range(3))
    print("input", xv, "target", yv, "prediction", round(pred, 4))
# about: 0.9467, 0.4667, -0.0133, -0.0133, 0.4667, 0.9467
# The plateau at about 0.005689 is the architecture's floor:
# three straight pieces approximating a curve. See the write-up.
