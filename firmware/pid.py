class PID:
    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        self.integral += error * dt
        # anti-windup: batasi kontribusi integrator
        if self.ki != 0:
            lim_min = self.out_min / self.ki
            lim_max = self.out_max / self.ki
            self.integral = max(lim_min, min(lim_max, self.integral))
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        out = self.kp * error + self.ki * self.integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, out))
