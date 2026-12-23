# A thermometer that returns the sample

A bath contains $`N`$ noninteracting spins with a known energy gap $`E`$. A single spin has state

```math
\tau_p=\mathrm{diag}(q,p),\qquad q=1-p,\quad
p=\frac{1}{1+\exp(E/k_{\mathrm B}T)} .
```

We work at a fixed $`0\lt p\lt 1/2`$ and put $`m=pq`$. Direct energy readout would give Fisher information $`N/m`$ about $`p`$. The same fraction of this benchmark survives conversion to temperature, since both informations acquire the factor $`(\partial_T p)^2`$.

## The experiment

The unknown population is $`x`$ near the nominal value $`p`$. The bath starts in $`\tau_x^{\otimes N}`$. Ancillas, probes and controls can depend on $`p`$. **Hold them fixed when differentiating in $`x`$ at $`x=p`$.** This convention tests sensitivity to a small change after calibration.

Each bath spin interacts once with a sensor qubit of the same gap. Write $`S`$ for SWAP. The known energy-conserving contact is

```math
U=cI-isS,\qquad c=\cos\theta,\quad s=\sin\theta,\quad \lambda=s^2 .
```

Use $`0\lt\theta\lt\pi/2`$. In a round the contacts act on disjoint pairs. A schedule fixes the number of contacts in each round in advance, using all $`N`$ spins in at most $`L`$ rounds. There is no access to the outgoing spins or a bath purification. Arbitrary joint preparation, quantum memory, adaptive instruments between rounds and a final collective measurement are allowed. Every outcome counts. The resources are bath spins and contact rounds. Preparation complexity, storage, control energy and readout time are separate costs.

For a classical record with probabilities $`P_x(y)`$, write

```math
F=\sum_{y:P_p(y)\gt 0}\frac{[\partial_x P_x(y)|_{x=p}]^2}{P_p(y)} .
```

Use the integral version for continuous outcomes. Maximizing over measurements gives the local quantum Fisher information. Every protocol processes the original thermal spins through a parameter-independent experiment, so $`F\le N/m`$. For example, one can condition on the initial energy string and use classical data processing.

## What comes back

Let $`\omega_B`$ be the final state of **all** bath particles at the nominal point, averaged over every record and traced over the apparatus. Measure the cost in nats by

```math
D=D(\omega_B\Vert\tau_p^{\otimes N})
=\mathrm{Tr}\,\omega_B(\log\omega_B-\log\tau_p^{\otimes N}) .
```

Exact return means $`D=0`$. Correlations with the apparatus are allowed. A bath conditioned on a particular outcome can change. The return criterion is stronger than a check of mean heat or even of every individual spin. Indeed, writing $`H`$ for von Neumann entropy,

```math
D=\sum_i D(\omega_i\Vert\tau_p)
+\sum_i H(\omega_i)-H(\omega_B).
```

The final two terms together measure correlations within the sample. For the same bath Hamiltonian, $`k_{\mathrm B}T D`$ is its increase in nonequilibrium free energy at temperature $`T`$. This identity omits the apparatus and its correlations with the sample.

## Two outputs of a contact

Tracing one qubit after expanding $`U(\rho\otimes\tau_x)U^\dagger`$ gives the sensor channel and the physical bath channel. For density matrices they are

```math
\begin{aligned}
\mathcal E_x(\rho)&=c^2\rho+\lambda\tau_x+ics[\rho,\tau_x],\\
\mathcal B_x(\rho)&=c^2\tau_x+\lambda\rho+ics[\tau_x,\rho].
\end{aligned}
```

For general operators multiply the constant term in each formula by $`\mathrm{Tr}\,\rho`$. An input excitation probability $`u`$ gives the bath probability $`x+\lambda(u-x)`$. The sensor coherence at matrix entry $`01`$ is multiplied by

```math
z_x=c^2-ics(1-2x),\qquad |z_p|^2=(1-\lambda)(1-4m\lambda).
```

Thus the phase changes at order $`\sqrt{\lambda}`$ and coherence decays at order $`\lambda`$ per contact. A gate that only mixes the one-excitation subspace and fixes the aligned states instead has multiplier $`c`$. It lacks the temperature-dependent phase used here.

**Two-spin test.** Prepare the two sensors as a classical mixture of $`00`$ and $`11`$ with probabilities $`q,p`$. Every outgoing spin is thermal at calibration. Their excitation covariance is $`m\lambda^2`$, since their conditional means share the same input bit. The joint cost is positive. This is why the complete sample appears in the return requirement.

[Theorems](README.md) · [Exact return](depth.md) · [Parallel limit](parallel-bound.md)
