# Finite checks

From the repository root, run the following with Python 3, NumPy and SciPy. The calculations are deterministic. They were tested with Python 3.12, NumPy 2.3 and SciPy 1.17.

```sh
python3 verification/check.py
```

## Two bath spins

At nominal excitation probability 1/4 and `sin θ = 0.31`, the script builds the collision matrices directly. It differentiates only the two thermal inputs. The tests use absolute tolerance `1e-12` for the matrix and moment identities.

- Reusing a single sensor leaves the joint bath state unchanged. The sensor–reference coherence has derivative of magnitude 0.467519.
- Parallel sensors with perfectly correlated excitation bits leave both bath marginals thermal. The joint bath still has relative entropy about 0.00004247 nats from the initial product state.
- For a second entangled parallel input, the measured sum has the predicted mean, derivative and variance. The observable gives zero on either exchange flag.

## Short chains

At exchange probability 0.0000001, propagate the density matrix and its derivative separately. Diagonalizing the sensor–reference output and summing the logarithmic derivative formula gives the information divided by the exchange probability. For one and two contacts the values approach 22/3 and 62/3, respectively. The script checks the [leading coefficients](../science/coefficient.md) within relative tolerance 0.000001. This tests the achieving chains only.

## Finite parallel probes

Here `λ = sin² θ = N^(−1/4)`, `κ = 1` and `m = p(1−p)`. The per-string probability law comes from mixing independent bits at a shared random excitation probability centered at 1/4. The input uses the **square roots** of those probabilities as coherent amplitudes. The readout bound is the squared slope of its mean divided by its variance, then divided by the number of bath particles.

| Particles | Joint relative entropy divided by λ² | Fisher information lower bound per particle |
| ---: | ---: | ---: |
| 256 | 0.731663 | 1.369379 |
| 2,048 | 0.837325 | 1.503772 |
| 16,384 | 0.895805 | 1.553355 |

The Gaussian bias has nominal variance `2m/(Nλ)` before truncation at seven standard deviations or an absolute displacement of 0.24, whichever is smaller. The script compares 301 and 601 grid points to within 0.001 and checks the final row to within 0.000001. It computes the bath cost from excitation counts because the bath law is diagonal and uniform within each count sector.

The table illustrates the approach to a cost ratio of 1 and an information rate of 8/5. The finite grid approximates the preparation for these sizes only. The [analytical argument](../science/README.md) controls the limiting procedure and establishes optimality.
