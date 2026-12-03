# Transfer model and figure of merit

A single excitation occupies a known sender rail basis. Its unknown amplitudes, possibly entangled with an untouched reference, must appear in the corresponding receiver rails. For example, a dual-rail qubit is a coherent superposition of one excitation in either of two modes. The vacuum is outside the code and records unsuccessful transfer when the receiver is empty.

## Dynamics and controls

Let $`S,R,B`$ denote the sender, receiver and bus one-excitation spaces, of dimensions $`d,d,r`$. The remaining system state is the vacuum. Write $`E=S\oplus R`$ and let $`W:S\to R`$ be the declared target isometry. All modes outside the sender start empty. In units with $`\hbar=1`$, the Hamiltonian on the one-excitation block is

```math
H(t)=
\begin{pmatrix}
H_S(t)\oplus H_R(t)&V(t)\\
V(t)^\dagger&H_B(t)
\end{pmatrix},
\qquad
V(t):B\to E.
```

The three local blocks may be arbitrary locally integrable Hermitian controls. All exchange between endpoint blocks runs through $`V`$. The model supplies open-loop, excitation-conserving control, with a pointwise cap $`\lVert V(t)\rVert_p\leq g`$ in Schatten norm for a fixed $`2\leq p\leq\infty`$. At $`p=2`$ this caps the sum of squared magnitudes of the calibrated hoppings at $`g^2`$. At $`p=\infty`$ it caps the largest singular value at $`g`$, so orthogonal coupling directions can each run at that strength. All waiting, tapering and local control time is included. The system runs without fresh excitations, environment monitoring or postselection.

Independent Markov loss from mode $`j`$ takes its excitation to system vacuum via $`\sqrt{\gamma_j}\lvert\mathrm{vac}\rangle\langle j\rvert`$. Both endpoints have the same population decay rate $`\kappa`$. Bus rates $`\Gamma_j`$ are positive and may differ. Throughout the sharp comparison take $`0\leq\kappa\lt\min_j\Gamma_j`$.

## End-to-end fidelity

The one-excitation block of the no-jump propagator $`A`$ solves

```math
\dot A=\left(-iH-\tfrac12\operatorname{diag}(\kappa I_E,\Gamma)\right)A,\qquad
A(0)=I,\qquad \Gamma=\operatorname{diag}(\Gamma_1,\ldots,\Gamma_r).
```

Here the no-jump propagator is a way to calculate the unconditional channel. Any jump leaves the excitation vacuum, which is invariant under subsequent controls. Tracing out sender and bus also yields receiver vacuum when an excitation survives outside the receiver. The resulting channel has one received-code Kraus operator $`K=P_R A(T)|_S`$, with the balance of probability in receiver vacuum. In particular its squared fidelity against the ideal transferred state, minimized over purifications of all input states, is

```math
F(K)=\min_{\rho\in\mathcal D(S)}
\bigl|\operatorname{tr}(\rho W^\dagger K)\bigr|^2.
```

This follows by taking the ideal-state expectation of the receiver-and-reference output. Only the Kraus operator into the received code contributes, and all sender density matrices occur as marginals of purifications. If $`K=aW`$ then the receiver implements a state-independent erasure channel of survival probability $`|a|^2`$, including on reference-entangled inputs. The analysis charges this full probability loss.

Let $`F_*(T;\kappa,\Gamma)`$ be the supremum of $`F(K)`$ over the specified controls at duration $`T`$, and let $`\epsilon_*(T)=1-F_*(T;\kappa,\Gamma)`$. Write $`\Delta=\Gamma-\kappa I_B`$, which is positive in the regime above. Pulling the scalar decay out of the propagator gives the exact fixed-duration identity

```math
A_{\kappa,\Gamma}(t)=e^{-\kappa t/2}A_{0,\Delta}(t),\qquad
F_*(T;\kappa,\Gamma)=e^{-\kappa T}F_*(T;0,\Delta).
```

The reduced problem with lossless endpoints and bus decay $`\Delta`$ is used for the converse and finite brackets. The factorization is an exact calculation in the same physical protocol, with elapsed time and every loss retained.

[Scientific account](README.md) · [Converse](converse.md) · [Pulse construction](pulses.md)
