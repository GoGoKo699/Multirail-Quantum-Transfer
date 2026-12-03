# Converse over coherent controls

The geometric quantity that must move is the whole encoded subspace. The converse bounds its speed using the rank of the instantaneous bus amplitude and the time integral of the accumulated loss.

## Finite-time statement

Use lossless endpoints and positive bus population-loss rates $`\Delta_1\leq\cdots\leq\Delta_r`$. Set $`m=\min(d,r)`$, and put $`q=p/(p-2)`$ with $`q=\infty`$ at $`p=2`$ and $`q=1`$ at $`p=\infty`$. Define

```math
S_p(\Delta)=\bigl\|(\Delta_1^{-1},\ldots,\Delta_m^{-1})\bigr\|_{\ell^q}.
```

For every control of duration $`T`$ with worst-input squared infidelity $`\eta`$, let $`a^2=(3g\eta/\Delta_1)^{2/3}`$. Then

```math
\eta\ \geq\
\frac{d\,\max(0,1-\eta-a^2)\,\arcsin^2\!\sqrt{1-\eta}}
     {g^2 S_p(\Delta)T}.
```

The right-hand side decreases continuously from a positive value to zero, which gives a scalar lower-bound root $`\eta_{\rm lb}(T)`$. Restore endpoint loss using the [exact common factor](model.md#end-to-end-fidelity) to obtain $`\epsilon_*(T)\geq 1-e^{-\kappa T}(1-\eta_{\rm lb}(T))`$.

## Bound the code distortion along the path

Let $`X(t):S\to E`$ and $`Y(t):S\to B`$ be the endpoint and bus blocks of the propagator restricted to the sender. With $`M=X^\dagger X+Y^\dagger Y`$, the local Hamiltonians and exchange cancel in the derivative

```math
\dot M=-Y^\dagger\Delta Y,\qquad
M(0)=I_S,\qquad M(t)\succeq (1-\eta)I_S.
```

For the last inequality, the final receiver overlap of every unit sender input with its target has squared modulus at least $`1-\eta`$, and $`M`$ decreases in the positive semidefinite order. Thus each fixed unit $`\psi`$ obeys $`\int_0^T\|\Delta^{1/2}Y(t)\psi\|^2\,dt\leq\eta`$.

For that same $`\psi`$, the rate of increase of $`f(t)=\|Y(t)\psi\|`$ is at most $`g`$. The bus Hamiltonian has zero real contribution to the derivative of the norm, loss decreases it, and the driving term satisfies $`\|V^\dagger X\psi\|\leq g`$. This bound also holds in the one-sided integral sense at zeros. From $`f(0)=0`$ and $`f(t_0)=b`$, integrate the backward ramp $`f(t)\geq b-g(t_0-t)`$ over the preceding $`b/g`$ time units. It gives $`\int_0^T f^2\,dt\geq b^3/(3g)`$. Taking the supremum over time and inputs yields

```math
\sup_t\lVert Y(t)\rVert_\infty\leq a,\qquad
X(t)^\dagger X(t)\succeq (1-\eta-a^2)I_S.
```

This rules out shortcuts that briefly store much of the logical state in a lossy bus while keeping the integrated loss small.

## Bound the speed of the whole subspace

Work in the interaction picture of $`H_S\oplus H_R`$. It preserves both endpoint subspaces and all singular values relevant to their angles. In this picture $`\dot X=-iVY`$, with an endpoint unitary absorbed into $`V`$. Assume $`1-\eta-a^2>0`$, since the stated bound is trivial otherwise. Let $`U(t)`$ be a horizontal orthonormal frame for the range of $`X(t)`$. Its derivative has the same singular values as

```math
(I-UU^\dagger)\dot X(X^\dagger X)^{-1/2}.
```

The integrated trace norm of this derivative is at least $`d\arcsin\sqrt{1-\eta}`$. Here is a direct argument. Let $`\sigma_i(t)`$ be the singular values of $`P_R U(t)`$, with left vectors $`r_i`$ in the receiver and right vectors $`v_i`$. Initially they are zero. At the end each is at least $`\sqrt{1-\eta}`$, because $`\|P_R X(T)\psi\|\geq\sqrt{1-\eta}\,\|\psi\|`$ and $`X^\dagger X\preceq I_S`$. For interior singular values, the vectors

```math
w_i=\frac{r_i-\sigma_i Uv_i}{\sqrt{1-\sigma_i^2}}
```

are orthonormal, and $`(\arcsin\sigma_i)'=\operatorname{Re}\langle w_i,\dot Uv_i\rangle`$ almost everywhere. At a repeated interior value choose singular vectors diagonalizing its first variation. Replacing the derivative of $`\arcsin s`$ by $`(1-s^2+\delta)^{-1/2}`$ gives trace-norm-dual weights of magnitude at most one. At the endpoints of the singular-value interval the singular-value derivative is zero almost everywhere on the corresponding level set. Integrate and take $`\delta\downarrow0`$. This is the trace-norm length bound for the sum of subspace angles.

Let $`P`$ project onto the range of $`\Delta^{1/2}Y`$. Its rank is at most $`m`$. Schatten Hölder and compression of the positive inverse-loss matrix give

```math
\begin{aligned}
\|VY\|_1
&\leq \|V\Delta^{-1/2}P\|_2\,\|\Delta^{1/2}Y\|_2\\
&\leq g\,\|\Delta^{-1/2}P\|_{2q}\,\|\Delta^{1/2}Y\|_2\\
&\leq g\,\sqrt{S_p(\Delta)}\,\|\Delta^{1/2}Y\|_2 .
\end{aligned}
```

In the last line the squared singular values of $`\Delta^{-1/2}P`$ are the eigenvalues of $`P\Delta^{-1}P`$. Each is bounded by the corresponding ordered eigenvalue of $`\Delta^{-1}`$ and at most $`m`$ are positive. This permits arbitrary bus rotations and time-varying use of all available modes. Combining the length bound, the bound on $`(X^\dagger X)^{-1/2}`$ and Cauchy–Schwarz in time gives

```math
d^2\arcsin^2\!\sqrt{1-\eta}
\leq
\frac{g^2 S_p(\Delta) T}{1-\eta-a^2}
\int_0^T\|\Delta^{1/2}Y(t)\|_2^2\,dt .
```

The integral is $`\operatorname{tr}(I_S-M(T))\leq d\eta`$, proving the finite bound. In particular, any sequence with $`\eta\to0`$ obeys $`T\eta\geq\pi^2 d/(4g^2 S_p(\Delta))(1-o(1))`$.

## Sharpen the finite lower bound

Separate spent bus loss and the surviving excitation outside the receiver. In the lossless-endpoint problem put $`h_0=1-\eta`$ and $`s_0=h_0-a^2`$, and define

```math
\ell=\frac{\operatorname{tr}(I_S-M(T))}{d},\qquad
\lambda=\frac{\operatorname{tr}(M(T)-X_R^\dagger X_R)}{d},
\qquad X_R=P_R X(T).
```

Both are nonnegative and $`\ell+\lambda\leq\eta`$ because $`X_R^\dagger X_R\succeq h_0 I_S`$. For $`s_0>0`$, improve the pointwise inverse Gram estimate by using

```math
\frac{1}{h_0-\lVert Y(t)\rVert_\infty^2}
\leq \frac{1}{h_0}+
\frac{\lVert Y(t)\rVert_\infty^2}{h_0s_0}.
```

The integral of $`\lVert Y(t)\rVert_\infty^2`$ is at most $`d\ell/\Delta_1`$. Apply Cauchy–Schwarz to the trace-norm speed with the integrated weight. The length is at most $`g\sqrt{S_p(\Delta)d\ell\,[T/h_0+d\ell/(\Delta_1 h_0 s_0)]}`$.

Let $`\alpha_i`$ be the final principal angles from the moving subspace to the receiver. The sum of their squared sines is the trace of $`U^\dagger(I-P_R)U`$. Since $`X^\dagger X\succeq h_0 I_S`$ at the end and $`\operatorname{tr}(X^\dagger(I-P_R)X)\leq d\lambda`$, the sum is at most $`d\lambda/h_0`$. Use $`\alpha_i\leq(\pi/2)\sin\alpha_i`$ and Cauchy–Schwarz to get required length at least $`(d\pi/2)(1-\sqrt{\lambda/h_0})_+`$. Define

```math
C=\frac{\pi^2d}{4g^2S_p(\Delta)},\qquad
c=\frac{Ch_0}{T+d\eta/(\Delta_1s_0)}.
```

The length bounds imply $`\ell\geq c(1-\sqrt{\lambda/h_0})_+^2`$. The minimum of $`\lambda+c(1-\sqrt{\lambda/h_0})_+^2`$ over nonnegative $`\lambda`$ is $`ch_0/(h_0+c)`$, by completing the square in $`\sqrt{\lambda/h_0}`$ on $`[0,1]`$ and checking the larger values. Rearrangement yields

```math
\eta\left[T+2C+\frac{d\eta}{\Delta_1 s_0}\right]\geq C.
```

The left-hand side increases strictly from zero to infinity while $`s_0>0`$. Its root gives a finite lower bound for every control, including errors with $`s_0\leq0`$. As $`T`$ grows with the remaining parameters fixed, the pulse gives $`\eta_*=O(T^{-1})`$ and the refined inequality gives $`\eta_*\geq C/T-O(T^{-2})`$.

[Model](model.md) · [Attainment](pulses.md) · [Optimized frontier](frontier.md)
