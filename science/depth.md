# Exact return and the number of rounds

[Model](model.md) · [All results](README.md) · [Small-depth coefficient](coefficient.md)

Let $`F_L^0`$ denote the supremum of local Fisher information about $`p`$ with at most $`L`$ rounds and zero joint bath cost at the nominal population. Suppose $`\lambda=\sin^2\theta\to0`$ and $`N\lambda\to\infty`$. Uniformly over $`1\le L\le N`$,

```math
F_L^0=\Theta_p\!\left(N\min\{1,L\lambda\}\right).
```

The subscript allows constants depending on the fixed interior population. The time resource here is the number of successive **contact** rounds. Parallel contacts in one round cannot pass a sensor between bath particles.

## What exact return forces

The channel from the incoming sensor to the outgoing bath is invertible as a linear map when $`\lambda\gt0`$. On traceless diagonal operators it multiplies by $`\lambda`$. On the two off-diagonal matrix units its multipliers have real part $`\lambda`$. It fixes $`\tau_p`$, which completes a basis. Its inverse need not be a physical channel.

Take a round with $`n`$ sensors. All fresh spins are independent of the past. Later operations cannot change the reduced state of the spins that have already left. If the final bath is exactly the initial product, then these $`n`$ outputs together with all earlier bath outputs form a product. Invert $`\mathcal B_p^{\otimes n}`$ on the new outputs, leaving the old ones alone. The incoming sensors must have state $`\tau_p^{\otimes n}`$ and be independent of earlier bath outputs in this marginal. Entanglement with other apparatus registers remains possible.

This argument also fixes the meaning of calibration. Even the very first nonempty round would need two different sensor populations to return the bath exactly at two distinct temperatures with the same settings. Thus the exact-return statement is necessarily local.

## An upper bound allowing feedback

Replace the inaccessible part of each contact by the Kraus isometry $`A`$ of the [parallel bound](parallel-bound.md). We use this replacement only to bound the information observed by the experimenter, after the constraint on the physical input marginal has been established. It reproduces the successive accessible states, since each environment is fresh and never revisited.

Purify the controls, including their classical records. At the nominal point choose the derivative of the isometry to be

```math
B=\dot A-ics(1-2p)A.
```

This change of global phase gives $`\mathrm{Tr}(\tau_p A^\dagger B)=0`$, and each component of $`B`$ is $`O_p(s)`$. In the derivative contributed by a single round, the squared norm is the sum of the individual costs. Indeed, every cross term is an expectation of two centered one-site operators on a product of thermal sensors. This uses the unconditional product marginal, even with coherent feedback. The contribution of a round of size $`n_j`$ thus has norm at most $`C_p\sqrt{n_j\lambda}`$. Subsequent isometries preserve that norm.

Adding the round derivatives by the triangle inequality and bounding pure-state information by four times the squared norm gives

```math
F\le 4 C_p^2\lambda\left(\sum_j\sqrt{n_j}\right)^2
\le 4 C_p^2 N L\lambda .
```

The direct bath bound $`N/m`$ supplies the other regime. [Separating the amplitude and phase derivatives](coefficient.md) improves this argument to a sharp leading constant when $`L\lambda\to0`$.

## A sensor that acquires phase at equilibrium

Prepare one sensor and an idle reference in

```math
|\psi_p\rangle=\sqrt q\,|00\rangle+\sqrt p\,|11\rangle .
```

Reuse the sensor for $`h`$ successive collisions. Trace out the reference when calculating the joint bath state. Initially the sensor and all spins are a product of identical thermal states at calibration. Every SWAP rotation leaves this product invariant. This establishes **exact joint return** for any length. For the readout, keep the reference. In the two-dimensional subspace spanned by $`00,11`$ the surviving coherence is $`\sqrt m\,z_x^h`$ with $`z_x=c^2-ics(1-2x)`$.

Measure the quadrature with upper-right entry $`-iz_p^h/|z_p|^h`$ on that subspace, assigning zero to the other two states. It has zero nominal mean and variance at most one. The absolute slope is

```math
2\sqrt m\,h|z_p|^h
\left|\partial_x\arg z_x\right|_{x=p},
\qquad
\partial_x\arg z_x\big|_{x=p}=\frac{2cs}{1-4m\lambda}.
```

Take $`h=\min\{L,\lfloor1/\lambda\rfloor\}`$. Since $`|z_p|^2=(1-\lambda)(1-4m\lambda)`$, the visibility stays bounded below by a positive constant. The information per chain is at least a constant times $`h^2\lambda`$ by the slope-to-variance bound.

Run $`\lfloor N/h\rfloor`$ chains in parallel. Fill leftover contacts with independent sensors prepared at the nominal thermal state. All contacts count. Since $`N\lambda\to\infty`$, these chains give the required lower bound. At depths of order $`1/\lambda`$ the readout retains a nonzero fraction of the direct thermal information.

## Why there is no conflict with equilibrium

Tracing the reference and asking whether the bath changed is one experiment. Measuring the sensor relative to that reference is another. A small change in the true bath population changes the phase per contact while the reference stays fixed. At the nominal point the sample can be returned exactly even though the apparatus and bath may be correlated. No statement of independence from the record, or recovery conditioned on it, is needed.
