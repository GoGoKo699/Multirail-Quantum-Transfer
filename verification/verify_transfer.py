"""Check the transfer construction in the one-excitation Lindblad model."""

from dataclasses import dataclass

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq


@dataclass(frozen=True)
class Window:
    """A unit-interval plateau with quintic shoulders of width ``edge``."""

    edge: float

    @staticmethod
    def _shoulder(x):
        value = x**3 * (10 - 15 * x + 6 * x**2)
        derivative = 30 * x**2 * (1 - x)**2
        integral = x**7 * (
            100 / 7 - 300 * x / 8 + 345 * x**2 / 9 - 18 * x**3 + 36 * x**4 / 11
        )
        return value, derivative, integral

    @property
    def area(self):
        return 1 - 2 * self.edge * (1 - 181 / 462)

    def evaluate(self, s):
        if s < self.edge:
            value, derivative, area = self._shoulder(s / self.edge)
            return value, derivative / self.edge, area * self.edge
        if s > 1 - self.edge:
            value, derivative, area = self._shoulder((1 - s) / self.edge)
            return value, -derivative / self.edge, self.area - area * self.edge
        return 1.0, 0.0, s - self.edge * (1 - 181 / 462)


def allocation(d, rates, p, kappa=0):
    """Return ordered mediator decay rates, active indices, and pulse weights."""
    rates = np.sort(np.asarray(rates, dtype=float))
    active = np.arange(1 if p == 2 else min(d, len(rates)))
    inverse_rates = 1 / (rates[active] - kappa)
    if p == 2 or p == np.inf:
        weights = np.ones(len(active))
    else:
        dual_norm = np.linalg.norm(inverse_rates, ord=p / (p - 2))
        weights = (inverse_rates / dual_norm) ** (1 / (p - 2))
    strength = np.sum(weights**2 * inverse_rates)
    np.testing.assert_allclose(np.linalg.norm(weights, ord=p), 1, atol=1e-12)
    return rates, active, weights, strength


def finite_time_lower_bound(d, rates, strength, kappa, g, duration):
    """Solve the converse after factoring out the common endpoint decay."""
    delta_min = np.min(rates) - kappa

    def angle_residual(eta):
        peak = (3 * g * eta / delta_min) ** (1 / 3)
        gap = max(1 - eta - peak**2, 0)
        angle = np.arcsin(np.sqrt(1 - eta))
        return d * gap * angle**2 / (g**2 * strength * duration) - eta

    cost = np.pi**2 * d / (4 * g**2 * strength)

    def refined_residual(eta):
        shape = 1 - eta - (3 * g * eta / delta_min) ** (2 / 3)
        return eta * ((duration + 2 * cost) * shape + d * eta / delta_min) - cost * shape

    cutoff = brentq(lambda eta: 1 - eta - (3 * g * eta / delta_min) ** (2 / 3), 0, 1)
    angle_root = brentq(angle_residual, 0, 1, xtol=1e-14)
    refined_root = brentq(refined_residual, 0, cutoff, xtol=1e-14)
    residual_error = max(angle_root, refined_root)
    return -np.expm1(-kappa * duration) + np.exp(-kappa * duration) * residual_error


def global_lower_bound(d, rates, strength, kappa, g):
    """Solve the refined finite-rate converse after optimizing over T."""
    delta_min = np.min(rates) - kappa
    cost = np.pi**2 * d / (4 * g**2 * strength)

    def gap(error):
        return 1 - error - (3 * g * error / delta_min) ** (2 / 3)

    def residual(error):
        shape = gap(error)
        return (-np.log1p(-error) + 2 * kappa * cost - 2 * np.sqrt(kappa * cost)) * shape + (
            kappa * d * error / delta_min
        )

    cutoff = brentq(gap, 0, 1)
    return brentq(residual, 0, cutoff, xtol=1e-14)


@dataclass(frozen=True)
class Pulse:
    gamma: np.ndarray
    weights: np.ndarray
    kappa: float
    g_effective: float
    width: float
    window: Window
    scale: float

    @property
    def delta(self):
        return self.gamma - self.kappa

    @classmethod
    def build(cls, d, rates, weights, strength, kappa, g, duration):
        width = duration / d
        window = Window(min(0.5, 2 / (width * g)))
        max_slope = 15 / (8 * width * window.edge)
        angle_scale = np.pi / (2 * width * window.area * strength)
        bound = angle_scale * (0.5 + max_slope / np.min(rates - kappa))
        if 2 * bound > g**2:
            raise ValueError("Duration is too short for the analytical coupling certificate.")
        g_effective = np.sqrt((g**2 + np.sqrt(g**4 - 4 * bound**2)) / 2)
        scale = angle_scale / g_effective
        np.testing.assert_allclose(np.hypot(g_effective, bound / g_effective), g, atol=1e-12)
        return cls(rates, weights, kappa, g_effective, width, window, scale)

    def values(self, s):
        value, derivative, area = self.window.evaluate(s)
        z = (self.scale * value) * (self.weights / self.delta)
        z_prime = (self.scale * derivative / self.width) * (self.weights / self.delta)
        angle = self.g_effective * self.width * self.scale * area * self.weights**2 / self.delta
        radial = -(z_prime + self.delta * z / 2) / (1 + z**2)
        tangent = self.g_effective * self.weights * value
        return z, angle, radial, tangent

    def exposure(self, s):
        breaks = [point for point in (self.window.edge, 1 - self.window.edge) if point < s]

        def integrand(t, ratio):
            z = ratio * self.window.evaluate(t)[0]
            return z**2 / (1 + z**2)

        return np.array([
            self.width * quad(integrand, 0, s, args=(ratio,), points=breaks, epsabs=1e-13)[0]
            for ratio in self.scale * self.weights / self.delta
        ])


def propagate(d, rates, active, pulse, p, g):
    """Integrate once per slot and inspect the entire propagated input basis."""
    dimension = 2 * d + len(rates)
    rates_full = np.r_[np.full(2 * d, pulse.kappa), rates]
    input_columns = np.arange(d)
    state = np.zeros((dimension, d), dtype=complex)
    state[:d] = np.eye(d)
    turns = np.zeros(d)
    amplitudes = np.ones(d)
    edge = pulse.window.edge
    times = np.unique(np.r_[np.linspace(0, 1, 11), edge / 2, edge, 1 - edge, 1 - edge / 2])
    max_error = 0.0
    max_coupling = 0.0

    for slot in range(d):
        rails = (active + slot) % d

        def matrix(s):
            _, angle, radial, tangent = pulse.values(s)
            angle += turns[rails]
            coupling = np.zeros((2 * d, len(rates)))
            coupling[rails, active] = radial * np.cos(angle) - tangent * np.sin(angle)
            coupling[d + rails, active] = radial * np.sin(angle) + tangent * np.cos(angle)
            return coupling

        def rhs(s, flat):
            amp = flat.reshape(dimension, d)
            coupling = matrix(s)
            derivative = -rates_full[:, None] * amp / 2
            derivative[:2 * d] -= 1j * coupling @ amp[2 * d:]
            derivative[2 * d:] -= 1j * coupling.T @ amp[:2 * d]
            return pulse.width * derivative.ravel()

        solved = solve_ivp(
            rhs, (0, 1), state.ravel(), t_eval=times, method="DOP853",
            atol=2e-12, rtol=2e-11, max_step=edge / 3,
        )
        assert solved.success, solved.message
        for index, s in enumerate(times):
            z, advance, _, _ = pulse.values(s)
            exposure = pulse.exposure(s)
            atten = amplitudes * np.exp(-pulse.kappa * s * pulse.width / 2)
            atten[rails] *= np.exp(-pulse.delta * exposure / 2) / np.sqrt(1 + z**2)
            angles = turns.copy()
            angles[rails] += advance
            predicted = np.zeros_like(state)
            predicted[input_columns, input_columns] = atten * np.cos(angles)
            predicted[d + input_columns, input_columns] = atten * np.sin(angles)
            predicted[2 * d + active, rails] = 1j * atten[rails] * z
            actual = solved.y[:, index].reshape(dimension, d)
            max_error = max(max_error, np.linalg.norm(actual - predicted))
            singular_values = np.linalg.svd(matrix(s), compute_uv=False)
            max_coupling = max(max_coupling, np.linalg.norm(singular_values, ord=p))

        state = solved.y[:, -1].reshape(dimension, d)
        turns = angles
        amplitudes = atten

    np.testing.assert_allclose(turns, np.pi / 2, atol=1e-12)
    assert max_error < 3e-8, max_error
    assert max_coupling <= g * (1 + 1e-12), max_coupling
    assert np.linalg.norm(state[:d]) < 3e-8
    assert np.linalg.norm(state[2 * d:]) < 3e-8
    return state[d:2 * d], max_error, max_coupling


def test_case(d, mediator_rates, kappa, p, g=1.0):
    rates, active, weights, strength = allocation(d, mediator_rates, p, kappa)
    unshifted_strength = allocation(d, mediator_rates, p)[-1]
    duration = np.pi / (2 * g) * np.sqrt(d / (kappa * unshifted_strength))
    pulse = Pulse.build(d, rates[active], weights, strength, kappa, g, duration)
    receive, integration_error, max_coupling = propagate(d, rates, active, pulse, p, g)

    action = kappa * duration + np.dot(pulse.delta, pulse.exposure(1))
    np.testing.assert_allclose(receive, np.exp(-action / 2) * np.eye(d), atol=3e-8)
    upper = -np.expm1(-action)
    area = pulse.width * pulse.window.area
    upper_action = kappa * duration + np.pi**2 / (4 * pulse.g_effective**2 * area * strength)
    upper_bound = -np.expm1(-upper_action)
    lower = finite_time_lower_bound(d, rates, strength, kappa, g, duration)
    global_lower = global_lower_bound(d, rates, strength, kappa, g)
    leading = np.pi / g * np.sqrt(kappa * d / unshifted_strength)
    assert global_lower <= lower + 1e-10, (global_lower, lower)
    assert lower <= upper + 1e-10, (lower, upper)
    assert upper <= upper_bound + 1e-10, (upper, upper_bound)
    assert max_coupling <= g * (1 + 1e-12)
    return duration, global_lower, lower, upper, upper_bound, leading, integration_error


def main():
    print("Rates and durations in units of g and 1/g. L* <= globally optimal error <= U.")
    print("  p   d  r       κ/g         gT         L*      L(T)          U    upper cert.    leading     U/leading   ODE error")
    configurations = (
        (3, [0.35, 0.9], np.inf),
        (2, [1.6, 0.9, 0.35], np.inf),
        (3, [0.35, 0.9], 2),
        (3, [0.35, 0.9], 4),
        (4, [0.35, 0.35, 0.35], np.inf),
    )
    unequal_three_rail_brackets = {}
    for d, rates, p in configurations:
        ratios = []
        for kappa in (2e-3, 2e-4, 2e-6):
            duration, global_lower, lower, upper, upper_bound, leading, error = test_case(d, rates, kappa, p)
            if d == 3:
                unequal_three_rail_brackets[p, kappa] = (global_lower, upper_bound)
            ratio = upper / leading
            ratios.append(ratio)
            print(f"{p:>3g} {d:>3} {len(rates):>2}  {kappa:9.1e} {duration:10.2f} "
                  f"{global_lower:10.6f} {lower:9.6f} {upper:10.6f} {upper_bound:14.6f} "
                  f"{leading:10.6f} {ratio:13.6f} {error:11.2e}")
        assert abs(ratios[-1] - 1) < 0.03, ratios

    equal_rates = [0.35, 0.35, 0.35]
    assert np.isclose(allocation(4, equal_rates, np.inf)[-1] / allocation(4, equal_rates, 2)[-1], 3)
    print("All 15 propagations and finite-rate comparisons passed.")

    for kappa in (2e-4, 2e-6):
        operator_upper = unequal_three_rail_brackets[np.inf, kappa][1]
        middle_lower = unequal_three_rail_brackets[4, kappa][0]
        assert operator_upper < middle_lower
    assert unequal_three_rail_brackets[4, 2e-6][1] < unequal_three_rail_brackets[2, 2e-6][0]
    print("Analytical finite-rate separations passed.")

    d, g, p, kappa, duration = 3, 2.0, 4, 0.01, 16.0
    rates, active, weights, strength = allocation(d, [0.7, 1.8], p, kappa)
    pulse = Pulse.build(d, rates[active], weights, strength, kappa, g, duration)
    shifted_pulse = Pulse.build(d, rates[active] - kappa, weights, strength, 0, g, duration)
    receive = propagate(d, rates, active, pulse, p, g)[0]
    shifted_receive = propagate(d, rates - kappa, active, shifted_pulse, p, g)[0]
    np.testing.assert_allclose(receive, np.exp(-kappa * duration / 2) * shifted_receive, atol=3e-8)
    print("Fixed-time common endpoint loss identity passed.")


if __name__ == "__main__":
    main()
