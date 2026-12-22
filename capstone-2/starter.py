# MDS Capstone 2 starter code.
#
# The tiny autodiff from MDS 2.02 (addition, multiplication,
# squaring), the rectified-linear operation added, and the
# momentum training-loop skeleton for the provided problem.
#
# WARNING, given fairly: this starter contains ONE deliberate
# defect, in a place Module 2 taught you to check. Your gradient
# checks exist to catch it. A check that never visits the region
# where the defect lives has not looked.
#
# Your tasks (see exercise.md):
#   1. Gradient-check EVERY operation below, at inputs in every
#      region where its behaviour changes, against a central
#      finite difference. Find and fix the defect.
#   2. Complete the momentum update where marked.
#   3. Run the training loop and report the loss trace.

# ---- The tiny autodiff (from MDS 2.02, plus relu) --------------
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
        out = Value(self.data if self.data > 0 else 0.0,
                    (self,), "relu")
        def _backward():
            self.grad += out.grad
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
# TODO (task 2): complete the velocity update inside the loop.
# The update keeps a fraction (0.9) of the previous velocity and
# subtracts the step size (0.05) times the current gradient; the
# parameter then moves by the new velocity.
if __name__ == "__main__":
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
            raise NotImplementedError(
                "task 2: write the momentum velocity update here")
            p.data += velocity[i]
