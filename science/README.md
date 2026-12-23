# Two limits on thermometry at equilibrium

[Experiment and definitions](model.md) · [Related work](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md)

A weak partial SWAP multiplies a sensor coherence by a complex number. The temperature enters its argument at first order in the collision angle. Exchange of energy and loss of coherence enter at second order. How much of this phase signal survives if the entire sample must come back in thermal equilibrium?

Use $`N`$ independent Gibbs qubits with nominal excitation probability $`p`$, $`0\lt p\lt1/2`$, and let $`m=p(1-p)`$. Each bath qubit is used once. Its only interaction is $`\exp(-i\theta\,\mathrm{SWAP})`$. Both results take the joint limit

```math
\lambda=\sin^2\theta\to0,\qquad N\lambda\to\infty .
```

All bounds refer to local Fisher information about the population at $`p`$. The experimental design is fixed when differentiating. The relative entropy $`D`$ compares the joint output bath, averaged over all records, to the initial product at $`p`$. Arbitrary external references are allowed. The available information from direct observation of every bath bit is $`N/m`$.

## Theorem 1. One simultaneous round

Let $`F_{\parallel}(N,\lambda,\delta)`$ be the supremum over parallel preparations and measurements with $`D\le\delta`$. At every fixed $`\kappa\gt0`$,

```math
\lim\frac{F_{\parallel}(N,\lambda,\kappa\lambda^2)}{N}
=\frac{16m}{1+2m+1/(2\sqrt{\kappa})}.
```

If $`\delta=o(\lambda^2)`$ the ratio tends to zero. Thus the first scale permitting a fixed positive fraction of direct information is a **total** budget of order $`\sin^4\theta`$ nats. There is no factor of $`N`$ in this cost.

1. The [upper bound](parallel-bound.md) derives a constraint on sensor number fluctuations from the statistics of the returned bath. A purification then bounds the best attainable phase information with those fluctuations.
2. The [preparation and readout](parallel-probe.md) spread coherent amplitudes across excitation counts, keep a reference per sensor and measure individual pairs. The optimal limit follows by approaching a smooth Gaussian distribution of excitation biases.

At $`p=1/4`$ and $`\kappa=1`$ the information per bath particle tends to $`8/5`$. Direct readout gives $`16/3`$. Their ratio is $`3/10`$. All one-spin marginals of the constructed bath are thermal. The small global cost pays for correlations.

## Theorem 2. Exact return in successive rounds

Let $`F_L^0`$ optimize over schedules of at most $`L`$ rounds with fixed layer sizes, arbitrary controls between them and $`D=0`$. For $`1\le L\le N`$,

```math
F_L^0=\Theta_p\!\left(N\min\{1,L\lambda\}\right).
```

For $`L\lambda\to0`$ the leading term is explicit,

```math
\frac{F_L^0}{N\lambda}
=\frac1m+2+16m(L-1)+o(L).
```

The [depth proof](depth.md) identifies the necessary product state within each round and exhibits a sensor that accumulates relative phase across successive particles. The [coefficient proof](coefficient.md) distinguishes changes in outcome weights from the coherent response. With one round the correct order is $`N\lambda`$ even with entanglement. Order $`1/\lambda`$ successive contacts suffice to recover a nonzero fraction of the direct information at zero cost to the nominal bath state.

## Interpretation and open boundary

The two theorems vary different resources. A small positive disturbance permits correlations across a parallel input. Successive contacts let a reference keep phase information even when the joint bath returns exactly. The results leave open the exact fraction at a nonzero limiting value of $`L\lambda`$ and the full tradeoff when both depth and disturbance are adjustable.

The return condition applies at one calibrated population. A fixed first round cannot return the joint bath exactly at two distinct populations. The apparatus may remain correlated with the sample. These statements give neither return for each outcome nor a global temperature estimator. See the [learning route](../learning/PARIS_BRIDGE.md) for a worked example of what is held fixed.
