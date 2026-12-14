class P2Quantile:
    """Jain-Chlamtac P² estimator for one quantile in [0, 1]."""

    def __init__(self, probability: float):
        if not 0 < probability < 1:
            raise ValueError("probability must be strictly between 0 and 1")
        self.p = float(probability)
        self.initial = []
        self.q = []
        self.n = []
        self.desired = []
        self.increment = [0.0, self.p / 2, self.p, (1 + self.p) / 2, 1.0]

    def add(self, value: float) -> None:
        x = float(value)
        if not __import__("math").isfinite(x):
            raise ValueError("value must be finite")
        if len(self.initial) < 5:
            self.initial.append(x)
            if len(self.initial) == 5:
                self.initial.sort()
                self.q = self.initial[:]
                self.n = [1, 2, 3, 4, 5]
                self.desired = [1, 1 + 2*self.p, 1 + 4*self.p, 3 + 2*self.p, 5]
            return
        if x < self.q[0]:
            self.q[0], cell = x, 0
        elif x >= self.q[4]:
            self.q[4], cell = x, 3
        else:
            cell = next(i for i in range(4) if self.q[i] <= x < self.q[i+1])
        for i in range(cell + 1, 5):
            self.n[i] += 1
        for i in range(5):
            self.desired[i] += self.increment[i]
        for i in (1, 2, 3):
            delta = self.desired[i] - self.n[i]
            direction = 1 if delta >= 1 else -1 if delta <= -1 else 0
            if direction and ((direction == 1 and self.n[i + 1] - self.n[i] > 1) or (direction == -1 and self.n[i - 1] - self.n[i] < -1)):
                a = (self.n[i] - self.n[i-1] + direction) * (self.q[i+1] - self.q[i]) / (self.n[i+1] - self.n[i])
                b = (self.n[i+1] - self.n[i] - direction) * (self.q[i] - self.q[i-1]) / (self.n[i] - self.n[i-1])
                candidate = self.q[i] + direction * (a + b) / (self.n[i+1] - self.n[i-1])
                if self.q[i-1] < candidate < self.q[i+1]:
                    self.q[i] = candidate
                else:
                    j = i + direction
                    self.q[i] += direction * (self.q[j] - self.q[i]) / (self.n[j] - self.n[i])
                self.n[i] += direction

    def estimate(self) -> float:
        if not self.initial:
            raise ValueError("no observations")
        if len(self.initial) < 5:
            ordered = sorted(self.initial)
            index = round(self.p * (len(ordered) - 1))
            return ordered[index]
        return self.q[2]
