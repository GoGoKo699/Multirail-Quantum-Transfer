# Multirail Quantum Transfer

**When does an extra bus mode improve quantum state transfer?** With an operator-norm cap, the longest bus lifetimes contribute additively, up to one mode per code dimension. With a cap on total squared coupling, the longest-lived mode alone attains the optimal leading fidelity.

An unknown state occupies one excitation across $`d`$ sender rails and may be entangled with a reference. It must reach $`d`$ receiver rails through $`r`$ lossy bus modes. Both endpoints lose population at rate $`\kappa`$. Sort the bus rates $`\Gamma_1\leq\cdots\leq\Gamma_r`$ and put $`m=\min(d,r)`$. At fixed dimensions, coupling cap $`g`$ and positive bus rates, the smallest worst-input infidelity over all durations obeys

```math
\epsilon_{\mathrm{opt}}(\kappa)
=\frac{\pi}{g}\sqrt{\frac{\kappa d}{S_p(\Gamma)}}+O(\kappa)
\qquad(\kappa\to0).
```

The error is one minus the worst-input unconditional squared fidelity.

| Coupling budget | Effective bus lifetime $`S_p(\Gamma)`$ |
|---|---|
| Frobenius norm, $`p=2`$ | $`1/\Gamma_1`$ |
| Schatten norm, $`2\lt p\lt\infty`$ | $`\lVert(\Gamma_1^{-1},\ldots,\Gamma_m^{-1})\rVert_{\ell^{p/(p-2)}}`$ |
| Operator norm, $`p=\infty`$ | $`\sum_{j=1}^m 1/\Gamma_j`$ |

An operator cap allows multiple orthogonal coupling directions to run at strength $`g`$. The Frobenius cap limits aggregate squared hopping to $`g^2`$. For equal-loss buses, the operator cap reduces the leading infidelity by a factor of $`\sqrt{m}`$ compared with a single mode at that cap.

The converse allows every coherent control in the stated exchange model. A cyclic pulse steers each sender–receiver rail pair using the selected bus modes and clears the bus after each slot. The receive map applies the same attenuation to every input, so the successful branch retains the full encoded state and its reference correlations. Unsuccessful attempts count as receiver vacuum. [Exchange model](science/model.md)

## Read the science

| Question | Source |
|---|---|
| Which controls, losses and fidelity define the task? | [Model](science/model.md) |
| What bounds the speed of a whole encoded subspace? | [Converse](science/converse.md) |
| Which pulse reaches the bound? | [Cyclic construction](science/pulses.md) |
| What can be certified at finite decay rates? | [Fidelity frontier](science/frontier.md#finite-rate-lower-and-upper-bounds) |
| Which ingredients come from earlier transfer theory? | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

The learning route starts with John Watrous's *The Theory of Quantum Information*, connects channel fidelity and matrix norms to the transfer problem, and includes exactly 30 project milestones. The reading guide locates the core statements and proof steps. [Learning route](learning/README.md) · [Milestones](learning/MILESTONES.md) · [Reading guide](llms.txt)

```bash
python -m pip install -r verification/requirements.txt
python verification/verify_transfer.py
```

The verifier integrates the open-system amplitudes for each sender basis vector, checks the common survival amplitude and bus clearing, and compares finite-rate fidelity bounds. [Verification guide](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact [Ruge Lin](mailto:gogoko699@gmail.com).
