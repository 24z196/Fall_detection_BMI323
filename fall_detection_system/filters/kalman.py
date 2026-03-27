class KalmanFilter:
    def __init__(self, q=0.01, r=0.1):
        self.q = q
        self.r = r
        self.x = 0
        self.p = 1

    def update(self, measurement):
        self.p += self.q
        k = self.p / (self.p + self.r)
        self.x += k * (measurement - self.x)
        self.p *= (1 - k)
        return self.x
