# From quantum channels to lossy transfer

An excitation initially occupies a superposition of sender modes. Each of those modes has a corresponding receiver mode. A successful transfer moves the entire superposition to the receiver. A lost excitation puts the receiver in vacuum. The delay matters because storage decays continuously, even when a rail is waiting for a turn on the bus.

## Educational anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The links use the standard-layout manuscript linked from the author's book page. [Edition and author-hosted access](https://cs.uwaterloo.ca/~watrous/TQI/)

| Read | Use in this project |
|---|---|
| §1.1.3, operator decompositions and norms. [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) | Use singular values to measure a coupling, a contraction and the horizontal motion of a subspace. |
| §2.1.3, reductions and purifications of quantum states. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) | Represent an unknown input correlated with an untouched reference by a purification of its sender marginal. |
| §§2.2.2–2.2.3, channel representations and examples. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=20) | Read the desired transfer as an isometric channel and include the vacuum output through a trace-preserving Kraus representation. |
| §3.2, including Definition 3.30 on mapping fidelity. [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=37) | Evaluate the coherence of the output on a purification. This project uses the **square** of Watrous's fidelity convention. |

Watrous's Schatten $`p=1,2,\infty`$ norms are the trace, Frobenius and operator norms, respectively. The first measures the total instantaneous rotation of the code subspace. The other two describe separate pointwise constraints on the endpoint-to-bus coupling matrix $`V(t)`$. The spectral norm bounds its strongest singular direction, and the square of the Frobenius norm bounds the sum of squared couplings in the specified mode basis. Turning that sum into a device drive-power budget requires a calibration relating the controls to effective hopping. [Model and budgets](../science/model.md)

## From a receive matrix to an unconditional channel

Let $`W`$ be the desired sender-to-receiver isometry and let $`K`$ denote the receiver block of the actual one-excitation propagator. A sender state $`\rho`$ produces an excitation at the receiver with probability $`\operatorname{tr}(K\rho K^\dagger)`$. The quantum channel includes the vacuum and takes the form

```math
\rho\longmapsto K\rho K^\dagger+
\operatorname{tr}[(I-K^\dagger K)\rho]\lvert\mathrm{vac}\rangle\langle\mathrm{vac}\rvert .
```

The second term accounts for the whole probability outside the receiver's one-excitation space, including loss to the environment and eventual excitation left elsewhere. The factor $`I-K^\dagger K`$ is positive because the passive evolution is contractive on the one-excitation sector. On a purification of $`\rho`$, the ideal output lives entirely in the receiver's code, orthogonal to the vacuum. Its overlap with the retained branch is $`\operatorname{tr}(\rho W^\dagger K)`$. Thus the unconditional squared fidelity for that purified input is $`\lvert\operatorname{tr}(\rho W^\dagger K)\rvert^2`$. Minimizing over all sender density matrices includes all possible reference correlations. [Operational fidelity and evolution](../science/model.md)

When the pulse produces $`K=\sqrt{s}\,W`$ with $`0\le s\le1`$, the same probability $`s`$ holds for every input. The excited receiver carries the exact target state whenever it arrives, and the unconditional squared fidelity is $`s`$. Both the vacuum cost and the transmitted coherence appear in a single test. [Pulse construction](../science/pulses.md)

## Two rails with unequal bus lifetimes

Set $`d=r=2`$. Suppose the bus population decays at rates $`\Gamma`$ and $`4\Gamma`$, with $`\Gamma>0`$. The endpoint population rate is $`\kappa`$ and the coupling cap is $`g`$. Under the operator-norm constraint, the two bus columns can rotate disjoint rails simultaneously at nearly the same coupling norm. The lower-loss bus supports four times the leading angular speed of the higher-loss bus at the optimizing allocation. Use two equal time slots. Give each rail the lower-loss bus in one slot and the higher-loss bus in the other. Each rail acquires $`2\pi/5`$ of rotation from the first bus and $`\pi/10`$ from the second, for the required total $`\pi/2`$. Each rail experiences the same attenuation and the same rotation. [Cyclic assignment and pulse action](../science/pulses.md)

The effective inverse-rate sum for this allocation is $`5/(4\Gamma)`$. Under the Frobenius cap, concentrating the squared-coupling allowance on the better mode attains the leading coefficient, with effective inverse rate $`1/\Gamma`$. At the respective optimal durations, the leading infidelities are

| Coupling constraint | Leading optimized infidelity |
|---|---|
| Operator norm | $`(\pi/g)\sqrt{(8/5)\kappa\Gamma}`$ |
| Frobenius norm | $`(\pi/g)\sqrt{2\kappa\Gamma}`$ |

The operator-budget result has a factor $`\sqrt{4/5}`$ relative to the Frobenius result at the same numerical cap. These statements apply as $`\kappa\to0`$ with the example's bus rates and coupling bound held fixed. The full two-rail control at finite duration includes the pulse ramps. [Transfer frontier](../science/frontier.md) · [Finite examples](../verification/README.md)

The two budget cases are endpoints of the Schatten family. For $`2\lt p\lt\infty`$, the cap limits the sum of the $`p`$th powers of the singular values. The effective lifetime is the $`\ell^{p/(p-2)}`$ norm of the selected inverse rates, between their maximum and their sum. [Finite-rate fidelity brackets](../science/frontier.md#finite-rate-lower-and-upper-bounds)

## Steps supplied by the research

Watrous supplies the channel, purification, fidelity and matrix language. The project uses it to obtain a bound that applies to any admissible control. High final fidelity keeps the endpoint columns well conditioned. Their range must move from the sender subspace to the receiver subspace, so the sum of its rotations requires a definite trace-norm action. The coupling budget and mediator rates bound how much of that action a given exposure to the lossy modes can supply. [Converse](../science/converse.md)

The construction starts with smooth rail rotations and small bus amplitudes. Solving for the required hoppings gives a cyclic schedule that clears the bus at slot boundaries and gives equal attenuation to every rail. The resulting mediator loss falls inversely with duration, while the endpoint loss grows with duration. The two terms meet at the optimal leading time scale. [Pulses](../science/pulses.md) · [Frontier](../science/frontier.md)

Continue with the [30-milestone map](MILESTONES.md) for the full route.
