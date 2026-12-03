# Project understanding map

The 12 background milestones connect a single excitation, a quantum channel, and the coupling constraints to the operational transfer task. The 18 research milestones follow the converse and the pulse design until they meet at the same fidelity frontier.

The [Watrous bridge](BRIDGE.md) gives the educational source and a worked example. The scientific files linked from each milestone contain the precise claims, proofs and assumptions.

## Background and preliminaries

### M01 The one-excitation code

**Question and target.** How does one excitation encode a state of dimension $`d`$? Associate each of $`d`$ orthogonal sender modes with a basis vector and explain how the same excitation can occupy a coherent superposition of those modes.

**Connection.** The amplitude vector describes one excitation across the rails, and the vacuum is an orthogonal physical output. This identifies both the information carrier and the loss flag. [Model](../science/model.md) · [Bridge](BRIDGE.md)

### M02 Sender and receiver subspaces

**Question and target.** What makes an arbitrary superposition arrive correctly? Starting from M01, describe a fixed isometry sending each sender basis vector to its corresponding receiver vector and extending linearly to the code.

**Connection.** The entire code moves between orthogonal subspaces. A correct basis arrival must also preserve the relative phases of superpositions. [Model](../science/model.md)

### M03 Purification and reference correlations

**Question and target.** How can an untouched reference reveal damage to the transferred state? Use M01–M02 to express a sender density matrix as the marginal of a pure joint input and identify which factor the transfer can act on.

**Connection.** Testing every joint input characterizes preservation of arbitrary sender-reference coherence. Its sender marginal will parameterize the fidelity calculation. [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Bridge](BRIDGE.md)

### M04 Vacuum decay and passivity

**Question and target.** Where does the excitation go when a mode loses population? Starting from M01, identify Markov jumps to vacuum and explain why passive number-conserving control leaves the vacuum empty of excitations thereafter.

**Connection.** Each loss event contributes an output orthogonal to the target excited code. The setup closes on the vacuum and one-excitation sectors. [Model](../science/model.md)

### M05 No-jump amplitudes and population

**Question and target.** How can a propagator of amplitudes account for population loss? Given M04, distinguish the rate in a population equation from the rate in its surviving amplitude equation and recognize the role of a diagonal loss matrix.

**Connection.** A contractive propagator tracks every initial code vector at once. Its lost norm supplies the probability of a vacuum branch. [Model](../science/model.md)

### M06 The unconditional receiver channel

**Question and target.** How does one write the channel observed at the receiver? Combine M02 and M04–M05 to project the surviving amplitude onto the receiver and put the remainder of the probability in receiver vacuum.

**Connection.** A Kraus description supplies a trace-preserving map whose excitation branch can retain coherent matrix elements. It includes loss and excitation left elsewhere. [Watrous §§2.2.2–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=20) · [Bridge](BRIDGE.md) · [Model](../science/model.md)

### M07 Worst-input squared fidelity

**Question and target.** What is the operational error when the input is unknown? Use M02–M03 and M06 to express the fidelity as the squared overlap with an ideal purified output, then minimize over sender marginals.

**Connection.** The vacuum branch has zero overlap with an ideal excited output. The resulting test penalizes loss as well as changes in amplitude and phase. [Watrous §3.2 and Definition 3.30](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=37) · [Bridge](BRIDGE.md) · [Model](../science/model.md)

### M08 Coupling singular values

**Question and target.** What do two experimentally distinct coupling bounds measure? Use the singular values of the endpoint-to-bus block from M05 to compare its largest singular value with the square root of the sum of their squares.

**Connection.** Disjoint active rails can contribute several singular values at the same time. The pointwise spectral and aggregate squared-coupling caps constrain that simultaneous use differently. [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Model](../science/model.md)

### M09 Decay rates and lifetimes

**Question and target.** Which time costs come with waiting for a bus? From M04–M05, identify the common rate for sender and receiver, the individual bus rates and their reciprocal lifetimes.

**Connection.** Endpoint loss still accumulates while an input waits in its sender or while transferred amplitude waits in the receiver. Mediator loss depends on the occupation of each bus mode. [Model](../science/model.md) · [Frontier](../science/frontier.md)

### M10 Principal angles of a code subspace

**Question and target.** How can a single geometric quantity describe approach to the whole receiver code? Combine M02 with the singular-value language of M08 to interpret the singular values of a projected orthonormal frame as cosines of angles.

**Connection.** Relative to the receiver, the sender starts with every angle at $`\pi/2`$. The target makes all those angles zero. Rotations within the moving code leave its span and these angles invariant. [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Converse](../science/converse.md)

### M11 Controls in a moving frame

**Question and target.** Which allowed controls can change sender-to-receiver progress? From M02, M05 and M10, identify the separate local Hamiltonian blocks and the endpoint-to-bus hopping, and explain what a block-diagonal endpoint frame absorbs.

**Connection.** A change of basis preserving the physical sender and receiver subspaces leaves their geometric separation intact. This lets a converse cover arbitrary local controls while charging the same coupling cap. [Model](../science/model.md) · [Converse](../science/converse.md)

### M12 The complete transfer problem

**Question and target.** What is held fixed, what is varied, and what counts as success? Combine M01–M11 into the task of minimizing worst-input unconditional infidelity over controls and duration, given the code dimension, modes, decay rates and chosen coupling constraint.

**Connection.** All elapsed time is charged under passive dynamics. A pulse design and a converse need the same allowed couplings and the same trace-preserving receiver channel. [Model](../science/model.md) · [Frontier](../science/frontier.md)

## Research and innovation

### M13 The integrated survival identity

**Question and target.** What exact amount of loss does a given trajectory accumulate? Use M05 and M09 to differentiate the surviving Gram matrix and identify the common endpoint term and the correction from the bus population.

**Connection.** The Hamiltonian part cancels from the derivative of the full Gram matrix. This gives a matrix budget on every input direction and connects physical loss to mediator exposure. [Converse](../science/converse.md)

### M14 Controlling short mediator excursions

**Question and target.** What prevents a large bus occupation from appearing in an arbitrarily short time? From M08, M11 and M13, bound the upward slope of the bus norm by the coupling cap and convert a hypothetical peak into a minimum preceding exposure.

**Connection.** The cubic exposure bound controls the largest bus excursion from the total loss. Local bus evolution can change phases or directions while leaving this norm-speed argument valid. [Converse](../science/converse.md)

### M15 A well-conditioned endpoint frame

**Question and target.** When does the instantaneous endpoint block carry a $`d`$-dimensional code? Use M13–M14 and the final target fidelity to bound the smallest singular value of the endpoint block along a sufficiently successful trajectory.

**Connection.** Polar normalization then produces an orthonormal frame on the full range. The condition estimate controls the difference between its geometric velocity and that of the unnormalized amplitudes. [Converse](../science/converse.md)

### M16 The sum of the required rotations

**Question and target.** Why must transferring a whole code accumulate $`d`$ times a one-rail rotation? Starting from M10 and M15, identify the derivative of the relative angles through the horizontal frame velocity and bound their sum by its trace norm.

**Connection.** The final receiver overlap fixes a rotation requirement for every code direction. Integrating the geometric speed turns high fidelity into a lower bound on total progress. [Converse](../science/converse.md)

### M17 Loss-weighted mediator usefulness

**Question and target.** How much instantaneous code rotation can the mediator supply with a given exposure? Combine M08, M13 and M16 to factor the rate-weighted bus amplitudes from the endpoint coupling and explain why at most $`\min(d,r)`$ bus directions enter.

**Connection.** Under the operator norm, the largest available inverse rates contribute to the sorted sum. Under the Frobenius norm, the same calculation gives the largest inverse rate times the total squared-coupling bound. [Converse](../science/converse.md) · [Frontier](../science/frontier.md)

### M18 From rotation speed to accumulated loss

**Question and target.** Why does the minimum leading mediator loss scale as one over the duration? Use M13 and M16–M17 to apply Cauchy–Schwarz to the integral of the square root of instantaneous exposure.

**Connection.** A fixed angular displacement must be paid for by a quadratic population exposure. Spreading it in time reduces that contribution to the lower bound. [Converse](../science/converse.md)

### M19 A finite-duration error obstruction

**Question and target.** How can a proposed small error fail at a specific finite duration? Combine M13–M18 to evaluate the survival loss, finite final angle, conditioning factor and exposure requirement at that duration.

**Connection.** The resulting implicit inequality constrains every admissible control in its stated small-error range. It gives the leading lower constant when the error tends to zero. [Converse](../science/converse.md) · [Frontier](../science/frontier.md)

### M20 Inverse design for one rail

**Question and target.** How can specified amplitudes determine the control needed to move one rail? Use the amplitude equations from M05 and the rail rotation from M10 to choose an endpoint direction, an orthogonal tangent and a small imaginary bus amplitude.

**Connection.** Solving those equations separates the hopping that advances the direction from the hopping that maintains the chosen bus amplitude against loss. [Pulses](../science/pulses.md)

### M21 Clearing the bus at slot boundaries

**Question and target.** How can the same bus be reused coherently in another slot? Starting from M20, connect zero endpoint values of the programmed bus amplitude with exact clearing and use a taper to fit the hopping under the cap.

**Connection.** The ramps enforce the boundary conditions while the long interior supplies the leading rotation. This treats each slot as an actual dynamical pulse. [Pulses](../science/pulses.md)

### M22 Cycling unequal mediator modes

**Question and target.** How can every rail acquire the same rotation and attenuation with unequal bus losses? From M17 and M20–M21, arrange disjoint assignments so that every rail visits each selected mediator for the same duration.

**Connection.** A slow and a fast bus can contribute distinct angular increments. The schedule gives each rail the same collection of increments and loss factors, including when there are fewer useful bus modes than rails. [Pulses](../science/pulses.md) · [Two-rail example](BRIDGE.md#two-rails-with-unequal-bus-lifetimes)

### M23 Preserving arbitrary coherent inputs

**Question and target.** Why does the constructed schedule transmit reference entanglement? Use M06–M07 and M20–M22 to show that the final receive block is one scalar times the target isometry.

**Connection.** Every superposition experiences the same retained amplitude. The fidelity is the probability of the coherent excitation branch in the full output. [Pulses](../science/pulses.md) · [Bridge](BRIDGE.md#from-a-receive-matrix-to-an-unconditional-channel)

### M24 Attained endpoint and mediator costs

**Question and target.** How much attenuation does the schedule actually accrue? From M09 and M20–M23, integrate the survival factor of one rail and combine the contributions from its visits and idle periods.

**Connection.** The endpoint contribution grows with the full duration and the leading mediator contribution decreases inversely with it. The loss-weighted pulse allocation gives the same coefficient as the geometric bound. [Pulses](../science/pulses.md) · [Frontier](../science/frontier.md)

### M25 The sharp fixed-time frontier

**Question and target.** How do the converse and pulses establish the best leading fidelity at a chosen time? Place M19 and M24 under the same limit of large duration and small cumulative endpoint loss, then match the coefficients of the two costs.

**Connection.** The constructive trajectory supplies the achievable side for the same channel criterion imposed on the whole control class. The fixed-time statement retains both contributions. [Converse](../science/converse.md) · [Frontier](../science/frontier.md)

### M26 The optimal storage–transport balance

**Question and target.** Where is the best operating time when storage and mediator loss compete? Minimize the leading expression from M25 and explain why the two leading costs are equal at that time.

**Connection.** The optimized infidelity is proportional to the square root of the endpoint loss rate at fixed bus losses, dimensions and coupling bound. The optimal duration grows as the storage lifetime improves. [Frontier](../science/frontier.md)

### M27 The value of an additional mode

**Question and target.** When does allocating another mediator buy fidelity? From M17, M22 and M25–M26, count the bus directions contributing under the operator-norm cap and use the inverse rates to quantify their benefit.

**Connection.** The best $`\min(d,r)`$ lifetimes enter the leading coefficient. A mode beyond that count changes the result only if it improves the selected lifetimes. [Frontier](../science/frontier.md) · [Two-rail example](BRIDGE.md#two-rails-with-unequal-bus-lifetimes)

### M28 How the coupling norm determines allocation

**Question and target.** How does the best mode allocation change with the Frobenius cap? Use M08, M17 and M26–M27 to explain why one longest-lived mode can supply all needed exposure efficiency and can be reused across the rails.

**Connection.** Intermediate Schatten caps interpolate between the two allocations by charging the $`p`$th powers of the singular values. A hardware comparison therefore identifies its effective hopping calibration and which norm represents the available controls. [Model](../science/model.md) · [Finite-rate fidelity brackets](../science/frontier.md#finite-rate-lower-and-upper-bounds)

### M29 Finite controls and reproducible evidence

**Question and target.** What can a direct integration of the designed pulses establish? Use M19 and M20–M28 to identify checks on endpoint action, bus clearing, coupling norms and fidelity under specified finite parameters.

**Connection.** Finite simulations test the construction and its quantitative approach to the predicted coefficient. The analytic converse is what extends the limit to all admissible controls. [Verification guide](../verification/README.md) · [Converse](../science/converse.md)

### M30 The complete transfer law

**Question and target.** How would one explain the leading resource law to someone designing a quantum interconnect? Synthesize M12–M29 by linking the full code rotation, the loss-weighted coupling budget, the cyclic construction and the elapsed-time balance.

**Connection.** The result predicts a fidelity frontier for deterministic one-excitation state transfer under specified passive controls and fixed dimensions in the weak endpoint-decay limit. Its two coupling budgets answer when adding bus modes improves that frontier. [Model](../science/model.md) · [Frontier](../science/frontier.md) · [Verification guide](../verification/README.md)
