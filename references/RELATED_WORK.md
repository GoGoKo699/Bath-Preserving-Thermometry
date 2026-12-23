# Where the constraint enters

[Scientific results](../science/README.md) · [Bibliography](references.bib)

## Returning a thermal sample

[Ziman and colleagues](https://arxiv.org/abs/quant-ph/0110164) study homogenization under repeated partial SWAPs. Their contraction and fixed point provide the collision physics used here, up to a choice of angle sign. In particular, invariance of two identical thermal inputs follows immediately from exchange symmetry. The [depth result](../science/depth.md) uses this familiar invariance to retain a phase signal relative to an idle reference. Its converse uses the inverse linear map from each incoming sensor to its physical bath output.

[Seveso and Paris](https://arxiv.org/abs/1803.00972) compare information and disturbance for measurements on a thermal qubit under several criteria. Our cost compares the entire unconditional output sample with its initial product state. An apparatus can keep all one-particle states fixed while changing this joint state. The [two-spin example](../science/model.md) makes that distinction testable.

## The access model matters

[Seah and colleagues](https://arxiv.org/abs/1904.12551) use an intermediary coupled to a thermal environment and read out a stream of ancillas. [Mendonça, Soares-Pinto and Paternostro](https://arxiv.org/abs/2407.21618) study information transfer across ancillary chains. Here every counted collision directly consumes access to a fresh bath particle, and the information in those initial particles is a ceiling.

[Sekatski and Perarnau-Llobet](https://arxiv.org/abs/2107.04425) derive thermometric limits per interrogation time for Markovian dynamics, including the role of a temperature-dependent coherent shift. [Santos and Nimmrichter](https://arxiv.org/abs/2612.04655) compare coherent with classical feedback, including a qubit in a bosonic thermal bath. Our one-round benchmark already permits arbitrary entanglement, quantum references and joint measurements. The separation concerns successive contacts under the same sample-return condition.

## What the channel bound contributes

[Paris](https://arxiv.org/abs/0804.2981v3) gives the local Fisher information and logarithmic derivative background used for the readouts. [Zhou and Jiang](https://arxiv.org/abs/2003.10559), especially Theorems 2 and 3, establish asymptotic channel-estimation bounds and attainability for unrestricted probes. Their fixed-channel results help explain why an advantage from reuse requires a careful statement of the constraint.

Here the physical realization determines the returned state. A different dilation can upper-bound information in the accessible channel, but substituting that dilation to compute physical disturbance could change the question. In the [parallel proof](../science/parallel-bound.md) a measurement on the actual bath limits the input variance. The environment rotation then balances that variance against one-site noise. The [matching probe](../science/parallel-probe.md) controls the entropy of the full sample in a simultaneous weak-coupling and many-particle limit.

These comparisons identify mathematical dependencies and differences in the experiments. The claims are confined to the stated collision and return model.
