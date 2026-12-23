# The leading coefficient before saturation

[Depth law](depth.md) · [Experiment](model.md)

In the exact-return problem take $`N\lambda\to\infty`$ and $`L\lambda\to0`$, allowing fixed or growing $`L`$. With $`m=p(1-p)`$ we obtain

```math
\frac{F_L^0}{N\lambda}
=\frac1m+2+16m(L-1)+o(L).
```

The part that can accumulate between rounds is the coherent phase response. A direct triangle inequality would also let the changes in outcome probabilities accumulate coherently. We separate those terms using an environment basis in which the leading amplitude changes are real scores.

## A centered derivative for one collision

Put $`d=1-2p`$, $`Z=\mathrm{diag}(1,-1)`$ and $`\lambda=s^2`$. Start from the [Kraus column](parallel-bound.md) with a constant phase change on the last three entries,

```math
\begin{aligned}
K_0&=cI-is\tau_p,& K_z&=-is\sqrt m\,Z,\\
K_+&=-is\sqrt p\,|1\rangle\langle0|,&
K_-&=-is\sqrt q\,|0\rangle\langle1|.
\end{aligned}
```

Here $`\dot K_0=isZ`$, and $`\dot K_j=a_{j} K_{j}`$ for the other three labels, where

```math
a_z=d/(2m),\qquad a_+=1/(2p),\qquad a_-=-1/(2q).
```

Set $`a_0=0`$. Rotate the first two entries with the unitary below and leave the others alone. Denote the whole rotation by $`U`$ and the resulting column by $`J=UK`$.

```math
U_{(0,z)}=
\frac{1}{\sqrt{1+v^2}}
\begin{pmatrix}1&iv\\iv&1\end{pmatrix},
\qquad v=s\sqrt m\,d .
```

Hold this rotation fixed at calibration. Use as a derivative the column

```math
B=U\dot K-icsd J+i a_z v P J,
```

where $`P`$ exchanges the first two components and annihilates the others. The two extra terms are anti-Hermitian environment rotations, allowed because only sensor statistics are being bounded. In fact $`J^\dagger P J=K_0^\dagger K_z+K_z^\dagger K_0`$ is $`O(s^2)`$. Subtract an additional scalar imaginary multiple of $`J`$, of order $`s^3`$, to set $`\mathrm{Tr}(\tau_p J^\dagger B)=0`$ exactly. Keep the symbol $`B`$ for the centered derivative.

Write $`\|B\|_\tau^2=\mathrm{Tr}(\tau_p B^\dagger B)`$. Direct expansion gives

```math
\begin{aligned}
J_z&=-is\sqrt m(Z-dI)+O(s^2),\\
B_0&=is(Z-dI)+O(s^2),\\
B_j&=a_jJ_j+O(s^2)\quad(j=z,+,-),\\
J^\dagger B&=is(Z-dI)+O(s^2).
\end{aligned}
```

For example, the added $`i a_z v J_0`$ in component $`z`$ supplies exactly the scalar part needed in $`a_{z} J_{z}`$ at order $`s`$. Define

```math
\mu=\sum_j a_j\mathrm{Tr}(\tau_p J_j^\dagger J_j),
\qquad R_j=(a_j-\mu)J_j,\qquad H=B-R .
```

Both parts are centered, with $`\mu=O(s^2)`$. The four leading squared norms of $`B_j`$ in units of $`s^2`$ are $`4m,d^2,q/(4p),p/(4q)`$. Only the first contributes to $`H`$ at that order. Hence

```math
\begin{aligned}
4\|B\|_\tau^2&=\lambda(1/m+2)+O_p(s^3),\\
\|H\|_\tau^2&=4m\lambda+O_p(s^3),\\
\|J^\dagger B\|_\tau^2&=4m\lambda+O_p(s^3).
\end{aligned}
```

## Which derivatives can add across rounds?

Let $`b_i,r_i,h_i`$ be the final tangent vectors obtained by inserting the respective derivative $`B,R,H`$ once, summed over all sites in round $`i`$ and propagated by the later nominal isometries. Their squared norms are the one-site costs times $`n_i`$ by the product marginal and centering proved in the [depth argument](depth.md).

For $`i\lt j`$ the real part of $`\langle r_i,b_j\rangle`$ is **exactly zero**. To see this, $`r_i`$ equals the undifferentiated state acted on by a real diagonal score on the environment of round $`i`$. Pull the overlap back to the input of round $`j`$. Its other factor is the sum of the anti-Hermitian operators $`J^\dagger B`$ on the new sensors. The factors commute because the earlier environment is never touched. Their product has purely imaginary expectation.

For the remaining overlap, the earlier vector has been propagated through round $`j`$ by the nominal isometry. Thus only the projection of $`b_j`$ back onto that range contributes. Its norm is $`\sqrt{n_j}\|J^\dagger B\|_\tau`$ by centering. Consequently,

```math
|\mathrm{Re}\langle b_i,b_j\rangle|
\le\sqrt{n_i n_j}\,(4m\lambda+O_p(s^3)).
```

Add all diagonal and cross terms and multiply by four. Using $`2\sum_{i\lt j}\sqrt{n_i n_j}\le N(L-1)`$ gives the claimed upper bound with error $`O_p(Ls)`$ after division by $`N\lambda`$.

## Matching chains

Reuse a purified thermal sensor as in the [depth construction](depth.md) for $`h=L`$ contacts. Set $`a=1-(1-\lambda)^h`$ and $`b=h\lambda`$, so $`a=b+O(b^2)`$. The output has two isolated population weights $`qxa`$ and $`p(1-x)a`$ and one block on $`00,11`$,

```math
C_x=\begin{pmatrix}
q(1-xa)&\sqrt m\,z_x^h\\
\sqrt m\,\overline{z_x}^{\,h}&p(1-(1-x)a)
\end{pmatrix}.
```

The isolated weights contribute $`a(q/p+p/q)`$. For clarity, the information of a positive two-dimensional block $`C`$, including its probability weight, is

```math
\frac{(\mathrm{Tr}\,\dot C)^2-4\det(\dot C)
+(\partial_x\det C)^2/\det C}{\mathrm{Tr}\,C}.
```

Indeed, in its eigenbasis the information is $`\sum_{ij}2|\dot C_{ij}|^2/(c_i+c_j)`$ for eigenvalues $`c_i`$. Expanding the determinants gives the displayed identity. Measuring the symmetric logarithmic derivative at calibration attains the sum of the block informations. This follows by solving $`2\dot C=AC+CA`$ for the Hermitian score $`A`$ and measuring its eigenbasis.

The split into phase and amplitude is explicit. The phase part of $`-4\det(\dot C)`$ is $`4m|z_p|^{2h}h^2(\partial_x\arg z_x)^2`$ at $`p`$, hence contributes $`16m h b(1+O_p(b))`$ after division by the trace. The real amplitude derivative of $`|z_x|^h`$ is $`O_p(b)`$, so the remaining terms in this determinant and the squared trace derivative are $`O_p(b^2)`$. Finally

```math
\det C_x=m[1-a+x(1-x)a^2-|z_x|^{2h}].
```

Using $`|z_x|^{2h}=(1-\lambda)^h(1-4x(1-x)\lambda)^h`$ gives $`\det C_p=4m^2 b+O_p(b^2)`$ and $`\partial_x\det C_x|_{p}=4md b+O_p(b^2)`$ by direct differentiation. The determinant ratio contributes $`4d^2 b+O_p(b^2)`$. Together the information per chain is

```math
b\left[1/m+2+16m(h-1)+O_p((1+h)b)\right].
```

Independent chains add information. At most $`L-1`$ unused positions need thermal dummy sensors, and $`L/N\to0`$. This proves the matching leading term throughout the stated regime. The optimum coefficient at nonzero limiting $`L\lambda`$ is left open.
