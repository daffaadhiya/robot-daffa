from pid import PID


def test_p_only_output():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(10, 8, 0.1) == 4.0


def test_output_saturated():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-50, out_max=50)
    assert pid.update(10, 0, 0.1) == 50


def test_zero_error_zero_output():
    pid = PID(kp=1.0, ki=1.0, kd=1.0)
    assert pid.update(5, 5, 0.1) == 0.0


def test_integral_does_not_windup():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, out_min=-10, out_max=10)
    for _ in range(1000):
        pid.update(100, 0, 0.1)
    assert pid.integral <= 10
