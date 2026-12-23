# Bath-Preserving Thermometry

**Can a thermometer learn the temperature of a spin sample while returning the whole sample to its original state?** At a calibrated temperature, one sensor reused across many weak contacts can retain a finite fraction of the available information. In a single parallel round that fraction vanishes, even with entangled probes and a collective measurement.

The distinction is visible in the phase of a sensor relative to an idle qubit. At equilibrium each encounter can leave the sensor and bath populations unchanged. A small deviation in temperature changes the phase, and repeated contacts add those changes coherently.

## How much information survives?

There are $`N`$ independent thermal spins. Each sees one partial SWAP of angle $`\theta`$ and is then inaccessible. Let $`\lambda=\sin^2\theta`$ be the probability of exchanging opposite energy bits. The weak-contact limit takes $`\lambda\to0`$ and $`N\lambda\to\infty`$. Direct energy measurement sets the benchmark.

| Protocol | Return of the entire bath | Fraction of direct Fisher information |
|---|---|---|
| One parallel round | Exact | Order $`\lambda`$ |
| At most $`L`$ successive rounds | Exact | Order $`\min\{1,L\lambda\}`$ |
| One parallel round | Relative entropy at most $`\kappa\lambda^2`$ | A positive limit for each fixed $`\kappa\gt0`$ |

**Example.** At an excitation probability of one quarter, allowing $`\lambda^2`$ nats of relative entropy across the whole sample lets a parallel probe retain **30%** of the direct information in the limit. Every individual spin can still have its original thermal state. The disturbance lies in the correlations.

For nominal excitation probability $`p`$, put $`m=p(1-p)`$. The optimal parallel fraction at budget $`\kappa\lambda^2`$ tends to

```math
\frac{16m^2}{1+2m+1/(2\sqrt{\kappa})}.
```

Any budget of smaller asymptotic order gives a vanishing fraction. [Read both theorems and their precise limits](science/README.md).

## What return means

The criterion compares the joint bath state after averaging over outcomes with its initial product state at the calibration point. The measurement record can remain correlated with the bath. Settings are fixed when differentiating. The results concern local sensitivity, and [exact return at two distinct temperatures](science/depth.md) is impossible for a single fixed design.

## Reading routes

- **Experiment.** Start with the [two-spin example and contact model](science/model.md), then follow [one sensor through a chain](science/depth.md).
- **Proofs.** Follow the [parallel bound](science/parallel-bound.md), [matching probe](science/parallel-probe.md) and [leading depth coefficient](science/coefficient.md).
- **Study.** Use the [estimation guide](learning/PARIS_BRIDGE.md), [30 milestones](learning/MILESTONES.md) and [comparison with prior work](references/RELATED_WORK.md).
- **Reproduce.** With Python 3, NumPy and SciPy, run the command below. The [verification guide](verification/README.md) gives expected values and explains the limits of finite checks.

```sh
python3 verification/check.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
