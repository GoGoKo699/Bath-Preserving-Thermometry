# How a bath measurement bounds the thermometer

[Model](model.md) · [Matching preparation](parallel-probe.md) · [All results](README.md)

Consider a single parallel round with arbitrary noiseless references. Write $`K`$ for the input sensor excitation count, interpreted either as a diagonal operator or as the random variable obtained by measuring it. Put $`V=\mathrm{Var}(K)`$. We take $`\lambda\to0`$ and $`N\lambda\to\infty`$ together at fixed nominal $`p`$. All logarithms are natural.

The proof relates two experiments. A hypothetical observer of the outgoing bath could see excess fluctuations. The actual experimenter can use the same fluctuations in the input to generate a large phase response. Both estimates must use the same $`V`$.

## A variance budget from the whole bath

Measure the outgoing excitation count $`H`$ in thought. The effects of a bath energy measurement pulled back to the sensors are diagonal, by the bath channel in the model. Consequently we may first sample a computational string $`X`$ from the input diagonal. Conditional on it, the output bath bits for this measurement are independent Bernoulli variables with parameters

```math
p+\lambda(X_i-p).
```

This statement about energy measurement holds even for coherent probes. We have made no assumption that the actual bath is diagonal. Put $`\Delta=K-Np`$. Total expectation and conditional variance give

```math
\begin{aligned}
\mathbb E H-Np &= \lambda\mathbb E\Delta,\\
\mathbb E(H-Np)^2-Nm
&=\lambda(1-\lambda)(1-2p)\mathbb E\Delta\\
&\quad+\lambda^2(\mathbb E\Delta^2-Nm).
\end{aligned}
```

For example, the conditional variance follows by summing $`r_i(1-r_i)`$ for the displayed probabilities $`r_i`$, using $`\sum_i(X_i-p)^2=Nm+(1-2p)\Delta`$.

Suppose $`D\le\kappa\lambda^2`$ for fixed $`\kappa\gt0`$. Relative entropy dominates the sum of the marginal costs. Convexity and the Bernoulli Pinsker inequality therefore give

```math
D\ge N d(\mathbb E H/N\Vert p)
\ge 2\lambda^2(\mathbb E\Delta)^2/N,
```

where $`d`$ is binary relative entropy. Thus $`\mathbb E\Delta=O(\sqrt N)`$. The mean bound alone says little about $`V`$.

Define $`W=(H-Np)^2/N-m`$. Under the undisturbed binomial law, denoted by subscript 0, this statistic has zero mean and variance $`2m^2+O(1/N)`$. Indeed the fourth centered moment is $`3N^2m^2+Nm(1-6m)`$. Hoeffding's bound gives $`\Pr_0(W+m\ge y)\le 2e^{-2y}`$ for nonnegative $`y`$. Hence the third absolute moment with a small exponential weight stays bounded uniformly in $`N`$. Taylor expansion at any fixed $`a\gt0`$ gives

```math
\log\mathbb E_0 e^{a\lambda W}
=a^2\lambda^2(m^2+O(1/N))+O_a(\lambda^3).
```

Data processing to the count followed by comparison with the exponentially tilted binomial law gives
$`D\ge a\lambda\mathbb E W-\log\mathbb E_0 e^{a\lambda W}`$. Divide by $`a\lambda^2`$. The preceding moment identity gives $`\mathbb E W/\lambda\ge\lambda V/N-o(1)`$. Minimizing $`\kappa/a+am^2`$ proves

```math
\limsup\frac{\lambda V}{N}\le v,\qquad v=2m\sqrt{\kappa}.
```

For $`D=o(\lambda^2)`$ apply this result for every positive $`\kappa`$. The variance constraint is **necessary**. The [construction](parallel-probe.md) checks the entropy itself.

## Relating variance to information

We use the [channel purification method](../references/RELATED_WORK.md). Write $`Z=\mathrm{diag}(1,-1)`$. Stack the following Kraus operators as a column $`A`$, evaluated at $`x=p`$. A dot differentiates their family in $`x`$.

```math
\begin{aligned}
A_0&=cI-is\tau_p,& A_z&=s\sqrt m\,Z,\\
A_+&=s\sqrt p\,|1\rangle\langle0|,&
A_-&=s\sqrt q\,|0\rangle\langle1|.
\end{aligned}
```

Multiplication recovers the sensor channel, $`A^\dagger A=I`$ and $`A^\dagger\dot A=icsZ`$. Rotating this *mathematical* environment changes no sensor statistics. The physical bath used to evaluate $`D`$ remains as in the model.

For a Hermitian matrix $`h`$ on the four labels, set

```math
B=\dot A-ihA,\qquad G=-iA^\dagger B,\qquad C=B^\dagger B-G^2 .
```

Here $`G`$ is Hermitian and $`C`$ is positive semidefinite. The derivative splits into $`iAG`$ and a term perpendicular to the range of $`A`$ with squared norm operator $`C`$. Purify the input, rotate each environment locally, and differentiate the tensor product. Perpendicular terms on distinct sites are orthogonal. The parallel terms add before taking the squared norm. Subtracting the pure state's overall phase gives the bound

```math
F\le 4\left(\sum_{i=1}^N\langle C_i\rangle+
\mathrm{Var}\left(\sum_{i=1}^N G_i\right)\right).
```

This also follows by applying Cauchy–Schwarz to each outcome derivative of a purified state after centering its phase. Arbitrary collective measurements and entangled inputs are included.

## Keeping the informative part of the phase

A rotation which removes the entire phase discards the benefit of knowing $`V`$. Instead take real constants $`a,b,u,d`$ and use the only nonzero entries

```math
h_{0z}=h_{z0}=a,\quad h_{zz}=b/s,\quad
h_{++}=u/s,\quad h_{--}=d/s .
```

Define $`2t=4a\sqrt m+pu-qd`$. The identity part of $`G`$ has no variance. The coefficient of $`Z`$ is

```math
cs-2acs\sqrt m-s(pu-qd)/2=s(1-t)+O(s^3).
```

In fact $`A_z^\dagger A_z`$ is scalar, and the two jump weights give opposite signs in the coefficient of $`Z`$. For the squared cost, $`B_0=O(s)`$, while the leading terms of the other three components are

```math
-i(aI+b\sqrt m Z),\quad
-iu\sqrt p\,|1\rangle\langle0|,\quad
-id\sqrt q\,|0\rangle\langle1|.
```

Since $`G^2=O(\lambda)`$ and the average sensor population tends to $`p`$, the mean cost per site tends to

```math
q(a+b\sqrt m)^2+p(a-b\sqrt m)^2+m(u^2+d^2).
```

Minimizing in $`b`$ leaves $`4ma^2+m(u^2+d^2)`$. At fixed $`t`$ its minimum is $`4t^2/J`$, where

```math
J=4+(p^2+q^2)/m=2+1/m .
```

This is weighted Cauchy–Schwarz with constraint vector $`(4\sqrt m,p,-q)`$ and weights $`(4m,m,m)`$. Since $`\sum Z_i=NI-2K`$, the bounded scaled variance controls the small remainder in the phase coefficient. Thus

```math
\limsup F/N\le 16\left[t^2/J+v(1-t)^2\right].
```

Take $`t=Jv/(1+Jv)`$. The bound is uniform over admissible strategies and yields

```math
\limsup F/N\le\frac{16v}{1+Jv}
=\frac{16m}{1+2m+1/(2\sqrt{\kappa})}.
```

At vanishing scaled cost the right side tends to zero. For positive scaled cost, the next step is to [prepare the matching state and measure it](parallel-probe.md).
