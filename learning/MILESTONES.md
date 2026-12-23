# Thirty milestones in bath-preserving thermometry

The first twelve build a single experiment from its thermal spins, reference, collision and two output states. The remaining eighteen follow the two proofs, then compare the resources they need. The [Paris guide](PARIS_BRIDGE.md) connects local estimation in Section 2 and the pure-state formulas in Section 4.1 to these questions.

## Background and preliminaries

### M01 · What is the unknown?

Use a known two-level gap to convert a local change in temperature into a change in excitation probability. This makes direct and indirect readout comparable.

Starting point · [Experiment](../science/model.md) · Paris §2

### M02 · How much information is in one spin?

Differentiate the two Bernoulli probabilities and weight each squared derivative by its inverse probability. Independent energy scores set the ceiling for the sample.

Uses M01 · [Experiment](../science/model.md) · Paris §2

### M03 · Which quantities stay fixed during calibration?

Separate the true population from the value used to set the apparatus. Differentiating the reference preparation would supply extra information.

Uses M01, M02 · [Paris guide](PARIS_BRIDGE.md) · Paris §2

### M04 · Why can a reference help?

Trace either half of a purified thermal pair, then locate the off-diagonal entry available to a joint measurement. The reference gives a phase standard while the sensor looks thermal.

Uses M03 · [Depth proof](../science/depth.md) · Paris §2

### M05 · What does the gate exchange?

Expand a partial SWAP on equal and unequal basis bits. Keep the phase of the aligned states. The aligned-state phases explain the difference from excitation exchange.

Uses M04 · [Experiment](../science/model.md) · Paris §2

### M06 · What reaches each output?

Trace each side of the collision and compare the population shifts and the coherence multiplier. The observer sees one channel and pays a cost on the other.

Uses M05 · [Experiment](../science/model.md) · Paris §2

### M07 · Why test the whole bath?

Recover the covariance of two outgoing spins with the same thermal input bit shared between their sensors. A one-site measurement misses a physical change in the sample.

Uses M06 · [Experiment](../science/model.md) · Paris §2

### M08 · What is the disturbance budget?

Split joint relative entropy into marginal deviations and correlations inside the sample. The budget can be positive at zero mean heat.

Uses M07 · [Experiment](../science/model.md) · Paris §2

### M09 · How does a signal slope witness information?

Apply Cauchy–Schwarz to the score and a centered outcome. Count zero scores as outcomes. The same readout argument applies to chains and simultaneous probes.

Uses M02, M03 · [Paris guide](PARIS_BRIDGE.md) · Paris §2

### M10 · Why differentiate a purification?

Express a pure-state tangent as a phase and a perpendicular vector, then trace out a register. This turns a measurement optimization into an upper bound.

Uses M04, M09 · [Parallel bound](../science/parallel-bound.md) · Paris §4.1

### M11 · How do probe energy and phase relate?

Express a collective Pauli sum in the basis of excitation strings. Identify the signs acquired upon a single flip. An energy distribution alone cannot determine a phase response.

Uses M04, M05, M09 · [Parallel construction](../science/parallel-probe.md) · Paris §2

### M12 · What must a fair comparison keep fixed?

Reconstruct the experiment from the initial Gibbs inputs to the final record, with a separate route to the discarded bath. This specifies what both optimizations charge and what they allow.

Uses M06, M08, M10, M11 · [Theorems](../science/README.md) · Paris §2

## Research narrative and results

### M13 · Why does a fixed gate constrain the input?

Invert the bath map on traceless diagonal and off-diagonal operators. Exact return now imposes an input condition.

Uses M12 · [Depth proof](../science/depth.md) · Paris §2

### M14 · Can past measurements evade this restriction?

Apply the inverse to a whole round while leaving past outputs untouched. Feedback still leaves a product sensor marginal within each round.

Uses M13 · [Depth proof](../science/depth.md) · Paris §2

### M15 · Why is there a factor for the number of rounds?

Center the derivative in a thermal state, sum squared norms within a round and add norms between rounds. Temporal accumulation has a quantitative ceiling.

Uses M10, M14 · [Depth proof](../science/depth.md) · Paris §4.1

### M16 · How can one sensor reuse a thermal fixed point?

Trace the reference for the return test, then keep it when computing the phase response. The same state supports two different observations.

Uses M04, M14 · [Depth proof](../science/depth.md) · Paris §2

### M17 · When does reuse stop helping in order?

Compare the growth of phase slope with the fall of visibility and choose the chain length. Parallel chains reach the ceiling in order using all contacts.

Uses M09, M15, M16 · [Depth proof](../science/depth.md) · Paris §2

### M18 · Which part of the derivative adds coherently?

Separate real changes in outcome weights from the response of a coherent phase. A past environment score has zero real overlap with a later tangent.

Uses M15, M17 · [Coefficient](../science/coefficient.md) · Paris §4.1

### M19 · Where does the small-depth coefficient come from?

Combine the two leakage weights with the phase and determinant of the surviving block. The small eigenvalue contributes even as its probability vanishes.

Uses M18 · [Coefficient](../science/coefficient.md) · Paris §2

### M20 · What survives a small return error?

Condition the outgoing count on the diagonal sensor string and compute its first two moments. An excitation fluctuation can reveal the parallel probe to the bath.

Uses M08, M12 · [Parallel bound](../science/parallel-bound.md) · Paris §2

### M21 · How does entropy constrain those fluctuations?

Tilt the reference count by its centered square and keep the binomial fourth-moment constant. A global entropy budget limits the input count variance.

Uses M20 · [Parallel bound](../science/parallel-bound.md) · Paris §2

### M22 · Which environment can be rotated?

Distinguish a change of Kraus representation in an upper bound from an operation on the actual sample. Only the former leaves the question unchanged.

Uses M10, M20 · [Parallel bound](../science/parallel-bound.md) · Paris §4.1

### M23 · Why retain some phase in the upper bound?

Minimize the one-site derivative cost at a fixed remaining generator strength. Balancing variance against local noise produces the parallel curve.

Uses M21, M22 · [Parallel bound](../science/parallel-bound.md) · Paris §4.1

### M24 · How is the collective input prepared?

Build a distribution over a common excitation bias and coherently prepare the square roots of string probabilities. The reference reveals the phase while the bath sees a classical mixture.

Uses M11, M23 · [Parallel construction](../science/parallel-probe.md) · Paris §2

### M25 · Does the preparation meet the full budget?

Expand the likelihood second moment and use a uniform lower bound on the likelihood to control relative entropy. The factor of one half in the entropy comparison fixes the constant.

Uses M21, M24 · [Parallel construction](../science/parallel-probe.md) · Paris §2

### M26 · Why smooth the excitation distribution?

Rewrite adjacent amplitude ratios as posterior root mean squares and bound their replacement errors. Smoothness controls the variance of a phase quadrature.

Uses M11, M24 · [Parallel construction](../science/parallel-probe.md) · Paris §2

### M27 · Why choose a Gaussian profile?

Use integration by parts to relate quadrature noise to the location score of the bias distribution. Compact smooth approximations approach the required variance and score simultaneously.

Uses M26 · [Parallel construction](../science/parallel-probe.md) · Paris §2

### M28 · Can separate pair measurements attain the bound?

Align the phase, include the exchange flags and divide squared slope by the variance of the sum. The achievable limiting fraction meets the arbitrary-measurement bound.

Uses M09, M23, M25, M27 · [Parallel construction](../science/parallel-probe.md) · Paris §2

### M29 · What can a finite calculation check?

Compare a two-spin density matrix with the general moment identities and a large finite packet with the limiting curve. Numerical agreement checks the implementation while the proof controls the limit.

Uses M17, M19, M28 · [Checks](../verification/README.md) · Paris §2

### M30 · How do space, time and return fit together?

Contrast exact return in one layer, exact return with reuse and approximate return in parallel at the same calibration. Identify the two proven limits and the open problem of varying both resources together.

Uses M17, M19, M28, M29 · [Theorems](../science/README.md) · Paris §2
