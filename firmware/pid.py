class PID:
    def __init__(self, kp):
        self.kp = kp

    def update(self, setpoint, measurement, dt):
        return self.kp * (setpoint - measurement)
