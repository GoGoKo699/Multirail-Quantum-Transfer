# Verification

From the repository root, run

```bash
python -m pip install -r verification/requirements.txt
python verification/verify_transfer.py
```

The script integrates the one-excitation propagator for the entire sender basis, including attenuation, at several points in each slot. It compares the signed endpoint and bus amplitudes with the [exact pulse trajectories](../science/pulses.md). It checks complete bus clearing, the common attenuation on every logical rail, and the selected coupling norm. The code also evaluates the analytic certificate for the coupling cap over the full continuous pulse. An additional pair of integrations checks the [common endpoint-loss factor](../science/model.md#end-to-end-fidelity).

The five configurations cover unequal rates, fewer bus modes than rails without exact divisibility, more bus modes than rails, equal rates, and Schatten exponents 2, 4 and infinity. Each is tested at three endpoint decay rates. The script uses quintic shoulders of length $`2/g`$ or half the slot if the slot is shorter. With $`x`$ the normalized coordinate on a shoulder, the rising profile is $`x^3(10-15x+6x^2)`$ and the falling profile is its time reverse.

## Reading the output

`L*` bounds the globally optimized squared infidelity from below, while `L(T)` bounds it at the displayed duration. `U` is the exactly designed pulse's infidelity, evaluated by quadrature. `upper cert.` bounds `U` from above using the analytic action bound. The [finite converse](../science/converse.md) and [pulse guarantee](../science/pulses.md) therefore bracket the global optimum by `L*` and `upper cert.`. The values in `leading` use the weak endpoint-loss law in the [frontier](../science/frontier.md).

For a three-rail example with bus decay rates of 0.35 and 0.90 in units of the coupling cap, the analytic brackets round outward as follows.

| Endpoint decay in units of the cap | Operator norm | Schatten 4 norm | Frobenius norm |
| --- | --- | --- | --- |
| 0.0002 | [0.03704, 0.03944] | [0.04191, 0.04454] | [0.04334, 0.04604] |
| 0.000002 | [0.003847, 0.003871] | [0.004375, 0.004401] | [0.004531, 0.004558] |

The script asserts the finite operator-norm separation from the Schatten 4 and Frobenius budgets at both rates. It also checks the separation between Schatten 4 and Frobenius at the smaller rate. These are dimensionless model examples. The integrations check the selected controls. The converse and asymptotic claims follow from their analytic proofs.
