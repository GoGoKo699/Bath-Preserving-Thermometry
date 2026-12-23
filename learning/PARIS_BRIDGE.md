# From Fisher information to bath return

[Thirty milestones](MILESTONES.md) · [Theorems](../science/README.md) · [Numerical examples](../verification/README.md)

Use Matteo G. A. Paris, [*Quantum estimation for quantum technology*, arXiv:0804.2981v3](https://arxiv.org/abs/0804.2981v3). Start with [Section 2, Local quantum estimation theory](https://arxiv.org/pdf/0804.2981v3#page=2). Return to [Section 4.1, Unitary families and the pure state model](https://arxiv.org/pdf/0804.2981v3#page=7) for the upper bounds.

| In the review | In this problem |
|---|---|
| Parameter being estimated | True excitation probability $`x`$ near the calibration $`p`$ |
| Repetitions of a measurement | Independent repetitions of an entire experiment if desired |
| Classical Fisher information | Information in the measurement record from one sample of $`N`$ spins |
| Quantum Fisher information | Best local information over all measurements of the accessible output |

The symbol $`\lambda`$ here always means the exchange probability. One experiment can involve many correlated probes. Its information need not be the single-probe value multiplied by the number of contacts.

## First calculate the benchmark

The energy bit equals one with probability $`x`$. At $`p=1/4`$ the log-likelihood derivative is $`4`$ for one and $`-4/3`$ for zero. Its variance is

```math
\tfrac14\,4^2+\tfrac34\,(-4/3)^2=16/3 .
```

The score of independent bits is a sum of centered scores. Hence the full sample carries $`16N/3`$. The same reasoning cannot be applied to a sum of correlated readouts without retaining the covariance terms.

## Keep the apparatus fixed

Prepare a sensor and reference with amplitudes $`\sqrt{3}/2`$ on $`00`$ and $`1/2`$ on $`11`$. One bath spin changes the sensor excitation probability to $`1/4+\lambda(x-1/4)`$. Its derivative is $`\lambda`$. Replacing the prepared probability by $`x`$ before differentiating would give one. That would give the apparatus a fresh temperature-dependent input.

The off-diagonal element of the pair is more revealing. It is $`(\sqrt{3}/4)z_x`$. A measurement perpendicular to its nominal complex phase responds linearly to a small rotation. With reuse that multiplier becomes $`z_x^h`$. Follow the [chain proof](../science/depth.md) to see why the phase gain eventually competes with the loss of visibility.

## How an observable gives a lower bound

Let $`M`$ be any fixed score assigned to the outcomes and $`S`$ their log-likelihood derivative. Differentiate the expectation and use $`\mathbb E S=0`$. Then

```math
(\partial_x\mathbb E M)^2
=\mathrm{Cov}(M,S)^2
\le\mathrm{Var}(M)F .
```

This is why an explicit measurement plus two moments suffices. The [parallel protocol](../science/parallel-probe.md) assigns zero to events outside its logical pair. It includes those events in the variance. At the example budget, the squared-slope bound approaches $`8/5`$ per particle. Dividing by $`16/3`$ gives $`30\%`$ of the direct information.

## Where the upper bound starts

In Section 4.1 the pure-state information is four times the squared length of the derivative perpendicular to the state. Appending inaccessible registers can only enlarge the set of possible measurements. One may therefore purify the experiment, compute this length and obtain an upper bound.

The choice of purification matters. A varying rotation on a register that the observer never receives can change the derivative length without changing any observed probabilities. The [parallel bound](../science/parallel-bound.md) chooses this rotation to keep track of the input excitation variance. Section 2 also gives the logarithmic derivative used to read the surviving block in the [coefficient proof](../science/coefficient.md).

## The extra physical question

The review explains how to measure sensitivity. To ask what happened to the sample, we must also specify the physical output channel on the bath. Start with the [two-spin example](../science/model.md). Two local thermometers would see their original thermal states, yet joint counts have acquired a covariance. This is exactly what the joint return condition can detect. The entropy constraint, its sharp scale and the effect of successive contacts are developed in the project proofs.
