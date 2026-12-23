# A parallel probe that attains the bound

[Upper bound](parallel-bound.md) · [Experiment](model.md) · [Numerical checks](../verification/README.md)

The design separates two tasks. The bath sees a classical distribution of sensor energies, while the receiver retains a coherent superposition of those same alternatives. One idle reference per sensor suffices.

Use $`q=1-p`$, $`m=pq`$, $`\lambda=\sin^2\theta`$ and $`v=2m\sqrt\kappa`$. Take $`0\lt w\lt v`$. Let $`T`$ be a centered real random variable of variance $`w`$, with a smooth compactly supported density $`f`$ of finite location Fisher information $`I_f=\int (f')^2/f`$ on its positive set. Set

```math
r=p+\frac{T}{\sqrt{N\lambda}} .
```

For this fixed density, $`r`$ stays inside a compact subinterval of $`(0,1)`$ for all sufficiently large $`N`$. Here $`T`$ is an auxiliary variable used to define amplitudes.

## Preparing the state

Encode a logical bit by $`|b\rangle\mapsto |b\rangle_S|b\rangle_R`$, with only $`S`$ taking part in the collision. For a bit string $`a`$ of weight $`k`$ define the amplitude per string by

```math
f_k=\sqrt{\mathbb E[r^k(1-r)^{N-k}]} .
```

Prepare $`\sum_a f_{|a|}|a\rangle_S|a\rangle_R`$. Normalization follows by the binomial theorem. A preparation route uses only $`N+1`$ weight probabilities. Prepare a register with amplitudes $`\sqrt{\binom Nk}f_k`$. With $`j`$ excitations still needed in $`l`$ empty slots, put amplitude $`\sqrt{j/l}`$ on a one and $`\sqrt{1-j/l}`$ on a zero, decrementing the counter on a one. The counter ends in zero and all strings of each weight have equal amplitude. Copy each computational bit coherently to its reference with a controlled NOT. These ideal rotations require classical computation of the amplitudes and coherent control. The round count charges only the bath interactions.

## Checking the complete returned state

Tracing the references removes all sensor off-diagonals for the purpose of computing the unconditional bath. The diagonal is a mixture of independent bits of parameter $`r`$. By the bath channel the outgoing law is a mixture of product Bernoulli laws of parameter $`p+\sqrt{\lambda/N}\,T`$. All one-spin marginals are exactly thermal.

Let $`R`$ denote its likelihood ratio against the initial product law. For independent copies $`T,T'`$, multiplication of the single-bit likelihoods gives

```math
\begin{aligned}
\mathbb E_0 R^2
&=\mathbb E\left(1+\frac{\lambda T T'}{mN}\right)^N,\\
\mathbb E_0(R-1)^2
&=\frac{N-1}{2N}\frac{\lambda^2 w^2}{m^2}+O_f(\lambda^3).
\end{aligned}
```

The linear term vanishes by centering and bounded support controls the tail uniformly. The factor of two between this second moment and the entropy cost matters. For any output string the likelihood for fixed $`T`$ is a product of $`N`$ factors $`1+\sqrt{\lambda/N}\,T(b_i-p)/m`$. Jensen's inequality applied to its logarithm, followed by $`\log(1+y)\ge y-Cy^2`$ near zero, gives $`\log R\ge -C_f\lambda`$ uniformly. Since the second derivative of $`r\log r-r+1`$ is $`1/r`$,

```math
D\le \tfrac12 e^{C_f\lambda}\mathbb E_0(R-1)^2
\le \left(\frac{w^2}{4m^2}+o(1)\right)\lambda^2 .
```

The strict choice $`w\lt v`$ leaves room for finite-size corrections. Conversely the input count has variance $`Nm+(N-1)w/\lambda`$, so the variance bound applied along any subsequence forces the same leading entropy coefficient.

## Why the phase noise is small

Use logical Pauli matrices on the ordered pair $`00,11`$, zero on $`01,10`$. Write $`X_\Sigma,Y_\Sigma`$ for their sums before the contacts. The input amplitudes are real, so $`\langle Y_\Sigma\rangle=0`$. We will show

```math
\frac{\langle X_\Sigma\rangle}{N}\to2\sqrt m,\qquad
\limsup\frac{\mathrm{Var}(Y_\Sigma)}{N\lambda}\le m I_f .
```

In the computational probability law, draw $`r`$ and then $`K\sim\mathrm{Bin}(N,r)`$. Let $`g(r)=\sqrt{r/(1-r)}`$. For $`K=k`$ the adjacent ratio $`f_{k+1}/f_k`$ is the conditional root mean square of $`g`$, and $`f_{k-1}/f_k`$ that of $`1/g`$. Omit terms with zero prefactors at the endpoints. Summing single-bit flips gives

```math
\langle X_\Sigma\rangle=2\mathbb E[(N-K)f_{K+1}/f_K] .
```

Uniform convergence of $`r`$ to $`p`$ on the chosen support gives the first limit. For $`Y_\Sigma`$ the opposite flip signs give the exact squared norm

```math
\mathrm{Var}(Y_\Sigma)=\mathbb E\left[\left(
 (N-K)\frac{f_{K+1}}{f_K}
 -K\frac{f_{K-1}}{f_K}\right)^2\right] .
```

Here the square is taken before averaging. For a positive bounded-away-from-zero Lipschitz function on this support, its conditional root mean square differs from its conditional mean by at most a constant times $`\mathrm{Var}(r\mid K)`$. Subtract the squares and divide by the sum to see this. Replacing the two ratios by means therefore changes the random difference by a term of bounded $`L^2`$ norm, since

```math
N^2\mathbb E[\mathrm{Var}(r\mid K)^2]
\le N^2\mathbb E[(r-K/N)^4]=O(1).
```

The last estimate is the fourth moment of the binomial sample mean conditional on $`r`$. Put $`h(r)=\sqrt{r(1-r)}`$ and let $`\pi`$ be the density of $`r`$. After replacement the random difference equals

```math
\mathbb E\left[\frac{Nr-K}{h(r)}\mid K\right]
=\mathbb E\left[\frac{(h\pi)'(r)}{\pi(r)}\mid K\right].
```

Indeed, the derivative of the binomial likelihood is the likelihood times $`(K-Nr)/h(r)^2`$. Integrate by parts, using the vanishing boundary density. By conditional Jensen the squared norm is at most $`\mathbb E[(h'+h\pi'/\pi)^2]`$. After division by $`N\lambda`$ the bounded derivative of $`h`$ drops out, while $`\pi'/\pi=\sqrt{N\lambda}\,f'(T)/f(T)`$. Uniform convergence of $`h^2`$ to $`m`$ and finite score variance prove the second limit. The earlier bounded error also vanishes on this scale.

## Readout on individual pairs

Write $`z=z_p`$ as in the [model](model.md). Use a Hermitian observable with entry $`-iz/|z|`$ at row $`00`$, column $`11`$, its conjugate at the reverse entry and zero elsewhere. Measure each pair and sum the scores $`-1,0,1`$ to form $`M`$. In particular both population exchanges yield a recorded zero.

The observable pulls back to $`|z|Y`$ at calibration. Its square is the no-exchange projector, whose mean is $`1-2m\lambda`$. Distinct pairs contribute the input cross moments multiplied by $`|z|^2`$. Using $`\partial_x z_x=2ics`$ gives

```math
\begin{aligned}
|\partial_x\mathbb E_x M|_{x=p}
 &=\frac{2c^3 s}{|z|}\langle X_\Sigma\rangle,\\
\mathrm{Var}_p M&=|z|^2\mathrm{Var}(Y_\Sigma)\\
&\quad+N\lambda(1+2m-4m\lambda).
\end{aligned}
```

Cauchy–Schwarz against the classical score bounds information below by squared slope divided by variance. Consequently

```math
\liminf F/N\ge \frac{16m}{1+2m+m I_f}.
```

At fixed variance $`w`$ one may approach $`I_f=1/w`$ by multiplying a Gaussian square root by a smooth even cutoff equal to one on $`[-R,R]`$ and zero outside $`[-2R,2R]`$, then squaring, normalizing and rescaling. The cutoff derivative is $`O(1/R)`$, so the squared derivative integral of the square root and the variance converge to their Gaussian values. First take the joint weak-contact limit for each fixed shape. Then approximate the Gaussian and let $`w`$ increase to $`v`$. This lower bound for the supremum meets the [upper bound](parallel-bound.md).

A classical random choice of energy strings has the same bath cost but erases the relative amplitudes. In that case even knowing the string leaves only independent population transitions with information of order $`\lambda`$ per particle.
