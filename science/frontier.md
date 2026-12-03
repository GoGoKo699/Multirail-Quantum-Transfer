# Optimal fidelity and finite-rate comparison

The [transfer model](model.md) fixes one unknown excitation across $`d`$ sender modes, $`r`$ independently decaying bus modes, and a pointwise Schatten cap $`g`$ on the endpoint–bus coupling. Sort the physical bus decay rates $`\Gamma_1\leq\cdots\leq\Gamma_r`$. The [converse](converse.md) and the [cyclic pulse](pulses.md) determine the leading optimum for fixed dimensions, positive bus rates and fixed coupling cap.

## Fixed time and optimized time

Let $`\Delta_j=\Gamma_j-\kappa>0`$, $`m=\min(d,r)`$, and set

```math
C_\kappa=\frac{\pi^2 d}{4g^2 S_p(\Delta)},\qquad
S_p(\Delta)=\left\|(\Delta_j^{-1})_{j=1}^{m}\right\|_{\ell^q},
\qquad q=\frac{p}{p-2}.
```

Use $`q=\infty`$ at $`p=2`$ and $`q=1`$ at $`p=\infty`$. In the problem with lossless endpoints and bus rates $`\Delta`$, the [refined converse](converse.md#sharpen-the-finite-lower-bound) bounds the optimal infidelity from below by $`C_\kappa/T-O(T^{-2})`$ at large $`T`$. Indeed, the pulse first supplies an infidelity of order $`T^{-1}`$ and the denominator of the converse then differs from $`T`$ by a bounded term. The pulse with fixed-width shoulders gives the matching upper estimate $`C_\kappa/T+O(T^{-2})`$. These estimates are uniform for $`\kappa`$ in a sufficiently small fixed neighborhood of zero on the nonnegative axis, with the remaining parameters fixed. The exact common endpoint-loss factor gives

```math
F_*(T;\kappa,\Gamma)
=e^{-\kappa T}\left[1-\frac{C_\kappa}{T}+O(T^{-2})\right].
```

Optimizing over elapsed time as $`\kappa\downarrow0`$ gives

```math
\epsilon_{\rm opt}(\kappa)
=1-\sup_{T>0}F_*(T;\kappa,\Gamma)
=2\sqrt{\kappa C_0}+O(\kappa),\qquad
T_{\rm lead}=\sqrt{C_0/\kappa},
\qquad C_0=\frac{\pi^2d}{4g^2 S_p(\Gamma)} .
```

The upper bound uses the pulse at $`T_{\rm lead}`$. The finite lower bound below applies to all durations. For potential optimizers the pulse's error is already $`O(\sqrt{\kappa})`$, so the correction in the lower bound is $`O(\kappa)`$. Replacing $`C_\kappa`$ by $`C_0`$ changes the leading term by $`O(\kappa^{3/2})`$. The displayed duration attains the leading optimum.

## What the budget buys

The leading infidelity is $`(\pi/g)\sqrt{\kappa d/S_p(\Gamma)}`$.

| Pointwise norm cap on the coupling | $`S_p(\Gamma)`$ | Equal bus decay rates $`\Gamma_j=\gamma`$ |
| --- | --- | --- |
| Frobenius, $`\lVert V\rVert_F\leq g`$ | $`1/\Gamma_1`$ | $`1/\gamma`$ |
| Schatten $`p`$, $`2\lt p\lt\infty`$ | $`(\sum_{j=1}^m\Gamma_j^{-q})^{1/q}`$ | $`m^{1-2/p}/\gamma`$ |
| Operator, $`\lVert V\rVert_{\rm op}\leq g`$ | $`\sum_{j=1}^m\Gamma_j^{-1}`$ | $`m/\gamma`$ |

The operator cap allows orthogonal coupling directions to use the full cap concurrently. With equal rates, that lowers the leading infidelity by a factor of $`\sqrt m`$ relative to the Frobenius cap at the same numerical $`g`$. A single longest-lived mode attains the Frobenius optimum. For an operator cap, modes beyond the longest-lived $`m`$ leave the leading coefficient unchanged. The Frobenius cap represents fixed total squared calibrated hopping. Relating it to drive power on a device requires its coupling calibration.

## Finite-rate lower and upper bounds

For any protocol of physical infidelity $`\epsilon`$, set $`\eta=1-e^{\kappa T}(1-\epsilon)`$, so $`0\leq\eta\leq\epsilon`$. Define

```math
s(x)=1-x-(3gx/\Delta_1)^{2/3},\qquad
D(x)=2C_\kappa+\frac{d x}{\Delta_1s(x)} .
```

The [refined converse](converse.md#sharpen-the-finite-lower-bound) gives $`\eta\geq C_\kappa/[T+D(\eta)]`$ where $`s(\eta)>0`$. If $`s(\epsilon)>0`$, then $`D(\eta)\leq D(\epsilon)`$. Since $`-\log(1-\epsilon)=\kappa T-\log(1-\eta)\geq\kappa T+\eta`$, arithmetic–geometric mean on the shifted time $`T+D(\epsilon)`$ gives

```math
-\log(1-\epsilon)
\geq 2\sqrt{\kappa C_\kappa}-\kappa D(\epsilon).
```

The monotone scalar boundary of this inequality gives a lower bound on the best infidelity across durations. Errors with $`s(\epsilon)\leq0`$ are above the domain containing the lower boundary. At specified duration the [pulse guarantee](pulses.md#allocate-the-coupling-and-cycle-the-rails) gives a finite upper bound by substituting the chosen taper and strength into its analytic action bound. This supplies an upper bound on the global optimum at every feasible pulse duration.

The [verifier](../verification/README.md) reports the following brackets for three rails, two bus loss rates of 0.35 and 0.90 in units of the cap, and smooth quintic shoulders. They bracket the optimal unconditional worst-input squared infidelity in the model.

| Endpoint decay in units of the cap | Operator norm | Schatten 4 norm | Frobenius norm |
| --- | --- | --- | --- |
| 0.0002 | [0.03704, 0.03944] | [0.04191, 0.04454] | [0.04334, 0.04604] |
| 0.000002 | [0.003847, 0.003871] | [0.004375, 0.004401] | [0.004531, 0.004558] |

The intervals certify the operator-cap improvement over both other budgets at either endpoint rate. At the smaller rate they also resolve the separation between the Schatten 4 and Frobenius caps. They use analytic bounds on the model and numerical evaluations of the specified pulses. The asymptotic error estimates take the weak endpoint-loss and long-time limits with fixed dimensions and rates.

[Scientific account](README.md) · [Model](model.md) · [Converse](converse.md) · [Pulse construction](pulses.md) · [Verification](../verification/README.md)
