# A cyclic pulse that preserves the full code

The control below applies to arbitrary known target isometry $`W`$. Choose orthonormal source rails $`s_i`$ and paired receiver rails $`r_i=Ws_i`$. During one time slot each active bus mode couples to the two endpoint rails of just one pair. The pulse steers that pair through a prescribed angle and clears the bus exactly at each slot boundary.

## Exact single-rail inverse design

Use the [common-loss reduction](model.md#end-to-end-fidelity), or retain endpoint loss directly when tracking amplitude. Write

```math
e_\theta=\cos\theta\,s_i+\sin\theta\,r_i,\qquad
f_\theta=\partial_\theta e_\theta.
```

Prescribe the surviving endpoint amplitude as $`\rho e_\theta`$ and bus amplitude as $`i\rho z`$, with $`\rho>0`$ and real $`z`$. For bus mode $`j`$, program its column of $`V`$ as $`v_e e_\theta+v_f f_\theta`$, where

```math
\dot\theta=v_f z,\qquad
v_e=-\frac{\dot z+(\Delta_j/2)z}{1+z^2},
\qquad
\frac{\dot\rho}{\rho}=-\frac{\kappa}{2}+zv_e .
```

Substitution into the propagator equation gives the two endpoint equations and $`(\rho z)'=-v_e\rho-(\Gamma_j/2)\rho z`$, so these amplitudes solve the exact damped evolution. If $`z`$ vanishes at both ends, the angle advances by $`\int v_f z\,dt`$ and the squared amplitude attenuation over that slot has exponent

```math
-\log\!\left(\frac{\rho_{\rm out}^2}{\rho_{\rm in}^2}\right)
=\kappa\tau+\Delta_j\int_0^\tau \frac{z(t)^2}{1+z(t)^2}\,dt .
```

The term $`\int 2z\dot z/(1+z^2)\,dt`$ cancels by the boundary conditions. Idle rails undergo scalar endpoint decay during the entire slot.

## Allocate the coupling and cycle the rails

Use the $`m=\min(d,r)`$ longest-lived modes. With $`\Delta`$ and $`S_p(\Delta)`$ as in the [converse](converse.md), choose nonnegative weights $`a_j`$ with $`\|a\|_{\ell^p}=1`$ that maximize $`\sum_j a_j^2/\Delta_j`$. This maximum is $`S_p(\Delta)`$ by vector Hölder. At $`p=2`$ put all coupling into one longest-lived mode. At $`p=\infty`$ use unit weights on all selected modes. For intermediate $`p`$, take $`a_j^p`$ proportional to $`\Delta_j^{-q}`$ with $`q=p/(p-2)`$.

Use $`d`$ slots of length $`\tau=T/d`$. In slot $`k`$, bus $`j`$ addresses rail $`i=(k+j)\bmod d`$ with zero-based labels. Each slot uses disjoint pairs, and each rail visits every selected bus exactly once. Let $`w:[0,\tau]\to[0,1]`$ be a continuously differentiable taper vanishing at both ends, with

```math
A_w=\int_0^\tau w(t)^2\,dt>0,\qquad
L_w=\sup_t|\dot w(t)|,\qquad
B_w=\tfrac12+L_w/\Delta_1 .
```

Define $`K_w=\pi B_w/(2A_w S_p(\Delta))`$. If $`K_w\leq g^2/2`$, choose the positive strength

```math
h^2=\frac{g^2+\sqrt{g^4-4K_w^2}}{2},\qquad
v_{f,j}(t)=h a_j w(t),\qquad
z_j(t)=\frac{\pi a_j w(t)}{2h A_w S_p(\Delta)\Delta_j}.
```

Use the exact $`v_e`$ from the single-rail equations. For each bus column, $`|v_{e,j}|\leq (K_w/h)a_j`$, since $`|\dot w|/\Delta_j+w/2\leq B_w`$. Column supports are orthogonal within a slot, so their Euclidean norms are the singular values of $`V`$. Each column norm is at most $`a_j\sqrt{h^2+K_w^2/h^2}=g a_j`$, establishing the physical coupling cap for all times.

Each assigned slot advances its rail by $`\pi a_j^2/(2 S_p(\Delta)\Delta_j)`$. The visits add to $`\pi/2`$ for every rail, and every rail has precisely the same loss action. Linearity therefore gives the exact receiver Kraus block as a positive scalar times $`W`$. By [the channel calculation](model.md#end-to-end-fidelity) this transfers the unknown state with its reference correlations on the successful branch, while charging all failed attempts in the unconditional fidelity.

The pulse's exact worst-input fidelity and a certified lower bound are

```math
\begin{aligned}
F_{\rm pulse}
&=\exp\!\left[-\kappa T-\sum_{j=1}^{m}\Delta_j
   \int_0^\tau \frac{z_j(t)^2}{1+z_j(t)^2}\,dt\right]\\
&\geq \exp\!\left[-\kappa T-\frac{\pi^2}{4h^2 A_w S_p(\Delta)}\right].
\end{aligned}
```

## Smooth switching and the slow limit

One choice of taper is a plateau at one between two shoulders of width $`\delta`$. On the rising shoulder use $`w(t)=\sin^2(\pi t/(2\delta))`$, and use its time reverse on the falling shoulder. For $`\tau\geq 2\delta`$ this gives $`A_w=\tau-5\delta/4`$ and $`L_w=\pi/(2\delta)`$. Both $`w`$ and its derivative vanish at outer ends, so the signed controls join continuously even when the assignment changes. Smooth compact shoulder replacements give the same large-slot limit.

For fixed $`\delta`$ and increasing $`\tau`$, $`K_w=O(1/\tau)`$ and $`h=g[1-O(\tau^{-2})]`$. The bus action is $`\pi^2d/(4g^2 S_p(\Delta)T)[1+O(1/T)]`$ at fixed dimensions and rates. The derivative of a column has a leading contribution bounded by $`g a_j L_w`$, with the moving endpoint basis and the derivative of the parallel component contributing $`O(a_j/\tau)`$ for a fixed differentiable shoulder with bounded second derivative almost everywhere. Consequently any fixed positive slew bound on the Schatten norm of $`\dot V`$ can be imposed for sufficiently large slots by choosing $`\delta`$ first with $`g L_w`$ below that bound. The leading transfer coefficient is unchanged.

[Converse](converse.md) · [Finite and asymptotic comparison](frontier.md) · [Verification](../verification/README.md)
