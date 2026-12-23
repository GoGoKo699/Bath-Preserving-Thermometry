"""Finite checks for weak partial-SWAP thermometry. Run with Python 3."""

import numpy as np
from numpy import kron
from numpy.testing import assert_allclose
from scipy.special import gammaln, logsumexp, rel_entr, xlogy

P = 0.25
M = P * (1 - P)
TAU = np.diag([1 - P, P])


def check_close(actual, expected):
    assert_allclose(actual, expected, atol=1e-12, rtol=0)


def two_contacts(ket, sensors, s):
    """Two bath spins last. Use row permutations to build actual SWAP matrices."""
    d = len(ket)
    size = 4 * d
    n = size.bit_length() - 1
    identity = np.eye(size)
    unitary = identity
    for i, sensor in enumerate(sensors):
        swap = identity.reshape([2] * (2 * n)).swapaxes(sensor, n - 2 + i)
        unitary = np.sqrt(1 - s*s) * unitary - 1j * s * swap.reshape(size, size) @ unitary

    def evolve(bath):
        joint = kron(np.outer(ket, ket.conj()), bath)
        out = (unitary @ joint @ unitary.conj().T).reshape(d, 4, d, 4)
        return out.trace(axis1=0, axis2=2), out.trace(axis1=1, axis2=3)

    # Differentiate the two Gibbs states, holding the input and readout fixed.
    dot = np.diag([-1, 1])
    bath, probes = evolve(kron(TAU, TAU))
    _, derivative = evolve(kron(dot, TAU) + kron(TAU, dot))
    return bath, probes, derivative


def direct_checks():
    s = 0.31
    c = np.sqrt(1 - s*s)
    z = c*c - 1j * c*s * (1 - 2*P)
    ideal = kron(TAU, TAU)

    # One reference, the same sensor twice.
    pair = np.sqrt([1 - P, 0, 0, P])
    bath, probes, derivative = two_contacts(pair, (1, 1), s)
    check_close(bath, ideal)
    check_close(probes[0, 3], np.sqrt(M) * z**2)
    check_close(derivative[0, 3], np.sqrt(M) * 4j * c*s * z)
    assert abs(derivative[0, 3]) > 0.1
    print(f"Serial: joint residual {np.linalg.norm(bath-ideal):.2e}, "
          f"coherence slope magnitude {abs(derivative[0, 3]):.6f}")

    # Two reference-sensor pairs, perfectly correlated logical bits.
    cat = np.zeros(16)
    cat[[0, 15]] = np.sqrt([1 - P, P])
    bath, _, _ = two_contacts(cat, (1, 3), s)
    for axis in [0, 1]:
        check_close(bath.reshape(2, 2, 2, 2).trace(axis1=axis, axis2=axis+2), TAU)
    check_close(bath, np.diag(bath.diagonal()))
    check_close(bath[3, 3] - P**2, M * s**4)
    cost = rel_entr(bath.diagonal().real, ideal.diagonal()).sum()
    assert cost > 0
    print(f"Thermal marginals: joint relative entropy {cost:.8g} nats")

    # Parallel input with mean excitation P per sensor and nonzero logical X.
    ket = np.zeros(16)
    ket[[0, 3, 12, 15]] = np.sqrt([0.60, 0.15, 0.15, 0.10])
    _, probes, derivative = two_contacts(ket, (1, 3), s)

    def pair_sum(entry):
        local = np.zeros((4, 4), complex)
        local[0, 3], local[3, 0] = entry, np.conj(entry)
        return kron(local, np.eye(4)) + kron(np.eye(4), local)

    readout = pair_sum(-1j * z / abs(z))
    x = ket @ pair_sum(1) @ ket
    y2 = np.linalg.norm(pair_sum(-1j) @ ket)**2
    check_close(np.trace(readout @ probes), 0)
    check_close(np.trace(readout @ derivative), -2 * c**3 * s * x / abs(z))
    check_close(np.trace(readout @ readout @ probes),
                abs(z)**2 * y2 + 2 * s**2 * (1 + 2*M - 4*M*s**2))
    print("Parallel: readout mean, slope and variance agree")


def short_chains():
    """Solve for the information in a sensor-reference pair after h contacts."""
    lam = 1e-7
    c, s = np.sqrt(1-lam), np.sqrt(lam)
    swap = np.eye(4).reshape(2, 2, 2, 2).swapaxes(0, 1).reshape(4, 4)
    unitary = kron(np.eye(2), c*np.eye(4) - 1j*s*swap)
    ket = np.sqrt([1-P, 0, 0, P])
    state = np.outer(ket, ket)
    derivative = np.zeros_like(state)

    def propagate(a):
        evolved = unitary @ a @ unitary.conj().T
        return evolved.reshape(4, 2, 4, 2).trace(axis1=1, axis2=3)

    for h in (1, 2):
        derivative = propagate(kron(derivative, TAU) + kron(state, np.diag([-1, 1])))
        state = propagate(kron(state, TAU))
        w, u = np.linalg.eigh(state)
        assert w.min() > 0
        amplitudes = u.conj().T @ derivative @ u
        info = np.sum(2*np.abs(amplitudes)**2/(w[:, None]+w[None, :]))
        leading = h*(1/M + 2 + 16*M*(h-1))
        assert_allclose(info/lam, leading, rtol=1e-6, atol=0)
        print(f"Chain length {h}: information/lambda {info/lam:.6f}")


def packet(n, points):
    """Finite quadrature of a centered, truncated Gaussian excitation bias."""
    lam = n**(-0.25)
    sigma = np.sqrt(2*M / (n * lam))
    radius = min(7, 0.24 / sigma)
    grid = np.linspace(-radius, radius, points)
    weights = np.exp(-0.5 * grid**2)
    weights /= weights.sum()
    k = np.arange(n + 1)
    log_choose = gammaln(n+1) - gammaln(k+1) - gammaln(n-k+1)

    def log_binomial(r):
        return log_choose + k * np.log(r) + (n-k) * np.log1p(-r)

    def mixture(width):
        mass = np.zeros(n+1)
        for t, weight in zip(grid, weights):
            mass += weight * np.exp(log_binomial(P + width*t))
        return mass / mass.sum()

    # Both diagonal bath distributions are uniform within each count sector.
    bath = mixture(lam * sigma)
    reference = log_binomial(P)
    reference -= logsumexp(reference)
    cost = (xlogy(bath, bath) - bath * reference).sum()

    # Square roots give amplitudes in the normalized symmetric Dicke basis.
    a = np.sqrt(mixture(sigma))
    ladder = np.sqrt((k[:-1]+1) * (n-k[:-1]))
    x = 2 * np.sum(ladder * a[:-1] * a[1:])
    y2 = np.sum((np.r_[0, ladder*a[:-1]] - np.r_[ladder*a[1:], 0])**2)
    z2 = (1-lam) * (1-4*M*lam)
    variance = z2 * y2 + n*lam * (1+2*M-4*M*lam)
    slope2 = 4 * (1-lam)**3 * lam * x**2 / z2
    return np.array([cost / lam**2, slope2 / (n * variance)])


if __name__ == "__main__":
    direct_checks()
    short_chains()
    print("    N   D/lambda^2    FI lower bound/N")
    for n in (256, 2048, 16384):
        result = packet(n, 601)
        assert_allclose(result, packet(n, 301), atol=1e-3, rtol=0)
        cost_ratio, bound = result
        assert 0 < cost_ratio < 1 and 0 < bound <= 1/M
        print(f"{n:5}   {cost_ratio:.6f}       {bound:.6f}")
    assert_allclose(result, [0.895805, 1.553355], atol=1e-6, rtol=0)
