---
title: 'sylt'
kind: 'project'
description: 'Longitudinal macroparticle tracker for synchrotrons, with longitudinal space charge and the effect of transverse motion on it.'
repo: 'https://github.com/alaut/sylt'
updated: 2026-12-23
---

sylt (**SY**nchrotron **L**ongitudinal **T**racker) is a Python package that tracks macroparticles turn by turn in longitudinal phase space $(\tau, w)$ through a single-harmonic RF system, with longitudinal space charge and its dependence on the betatron amplitude of each particle. The inputs are the ring (radius, harmonic number, gap voltage, transition gamma, beam-pipe aperture, average beta and dispersion functions) and the bunch (energy, rms length and energy spread, intensity, rms transverse emittance). The outputs are the particle coordinates on each turn, phase-space plots, and the synchrotron frequency of each particle against its amplitude. References [1] and [2] apply the model to the CERN PS. Source: [github.com/alaut/sylt](https://github.com/alaut/sylt).

## Model

Three pages give the equations that sylt integrates:

- [sylt: Longitudinal Tracking](/sylt/spm): equations of motion, the one-turn map, and the dependence of the synchrotron frequency on amplitude.
- [sylt: Space-Charge Voltage](/sylt/sc): the space-charge voltage added to the RF voltage, its effect on the synchrotron frequency, and the correction it requires when the gap voltage is inferred from a measured synchrotron frequency.
- [sylt: Transverse Motion](/sylt/tm): the turn-averaged geometry factor assigned to each particle.

The notes [Longitudinal Beam Dynamics](/notes/lbd), [Longitudinal Space Charge Impedance](/notes/sc) and [The Effective Space Charge Geometry Factor](/notes/g_bar) derive these results; [Notation and Conventions](/notes/notation) lists the symbols.

## Usage

The package has three classes.

```python
from sylt.tracking import Bunch, Ring, Tracker
```

`Ring` holds the machine and RF parameters.

```python
ring = Ring(
    R=100,          # machine radius (m)
    h=8,            # rf harmonic
    Vg=80e3,        # gap voltage (V)
    gamma_t=6.1,    # transition
    )
```

`Bunch` draws `n` macroparticles from a distribution in $(\tau, w)$ whose projections are [binomial](/notes/binomial) with exponent $m = 1.1$ and rms widths `sig_tau` and `sig_w`. `E` is the total energy in eV.

```python
bunch = Bunch(
    E=2.938272e9,   # particle energy (eV)
    n=50_000,       # number of macroparticles
    sig_w=4e6,      # rms energy width
    sig_tau=30e-9,  # rms bunch length
    )
```

Space charge requires the bunch intensity `N` and rms transverse emittance `sig_eps`, and the beam-pipe aperture radii `b`, average beta function `beta` and average dispersion function `D` of the ring, for the horizontal and vertical planes. The ring values below are the defaults. `Ring` converts them to arrays when it is constructed, so a change after construction requires a second call to `__post_init__`.

```python
bunch.N = 200e10            # number of particles
bunch.sig_eps = 3e-6        # rms transverse emittance (m)

ring.b = (73e-3, 35e-3)     # beam pipe aperture radius (m)
ring.beta = 17              # average beta function
ring.D = (2.66, 0)          # average dispersion function
ring.__post_init__()        # convert the optics to arrays
```

Transverse motion requires a Courant–Snyder invariant for each macroparticle. With `eps = None`, `Tracker` draws the invariants in both planes from the exponential distribution of a Gaussian beam with rms emittance `sig_eps`.

```python
bunch.eps = None
```

`Tracker` computes the revolution period, slip factor and small-amplitude synchrotron frequency. Each call to `track` advances the bunch by one turn: it updates the bunch centroid and rms widths, applies the RF and space-charge voltage as an energy kick, and then applies the drift in $\tau$.

```python
tracker = Tracker(bunch, ring)

for turn in range(10_000):
    tracker.track()
```

`clean` sets the coordinates of particles outside the separatrix to NaN, and `show` plots the bunch in phase space (Fig. 1).

```python
tracker.clean()
tracker.show()
```

<figure>
<img src="/assets/sylt/demo.png" alt="Four phase-space scatter plots of a bunch: x against x prime, y against y prime, x against y, and tau against w inside the separatrix">
<figcaption>

**Fig. 1.** Output of `show`: projections on $(x, x')$, $(y, y')$, $(x, y)$ and $(\tau, w)$, with histograms and the rms ellipse (orange) labeled with its emittance and Twiss parameters. In the $(\tau, w)$ panel the magenta curves are the separatrix and the trajectory of amplitude $\sigma_\tau$. The bunch was mismatched with `Tracker.match(k=0.5)` and tracked for 1,000 turns (`examples/demo_spm.py`).

</figcaption>
</figure>

## Ghost particles

With the bunch statistics held fixed, the macroparticles act as ghost particles: the space-charge voltage follows from the centroid and rms widths given to `Bunch`, independent of where the particles are placed. `Bunch.FROZEN_MEAN` and `Bunch.FROZEN_WIDTH` hold the centroid and widths. Three trackers then separate the amplitude-dependent frequency spread of single-particle motion (SPM), the frequency shift from space charge (SC), and the spread added by transverse motion (TM). In Fig. 2 the ghost particles start at $w = 0$, spread in $\tau$ from the bucket center to its edge.

```python
trackers = {
    'SPM': Tracker(Bunch(E, sig_tau, sig_w, n), ring),
    'SPM+SC': Tracker(Bunch(E, sig_tau, sig_w, n, N, sig_eps), ring),
    'SPM+SC+TM': Tracker(Bunch(E, sig_tau, sig_w, n, N, sig_eps, eps=None), ring)
}

for key, tracker in trackers.items():

    tracker.bunch.FROZEN_MEAN = True
    tracker.bunch.FROZEN_WIDTH = True

    for turn in range(2_000):
    
        tracker.track()
        tracker.clean()
    
        ax.plot(tracker.bunch.tau, tracker.bunch.w, label=key)
```

<figure>
<img src="/assets/sylt/comparison.gif" alt="Animation of ghost particles in tau-w phase space winding into spirals inside the separatrix for SPM, SPM+SC and SPM+SC+TM">
<figcaption>

**Fig. 2.** Ghost particles (large dots) launched at $w = 0$ between the bucket center and its edge and tracked with SPM, SPM+SC and SPM+SC+TM. Small dots are the other macroparticles of each bunch; the magenta curve is the separatrix.

</figcaption>
</figure>

## Synchrotron frequency

Recording $\tau$ for every particle on each turn gives its synchrotron frequency. `compute_synchrotron_frequency` in `sylt.analysis` returns, for each particle, the maximum of $\tau$ and the frequency of the largest peak of its FFT.

```python
DATA = {}
for i, (key, tracker) in enumerate(trackers.items()):
    tracker.bunch.FROZEN_MEAN = True
    tracker.bunch.FROZEN_WIDTH = True

    tau = []
    for turn in range(500_000):
        tracker.track()
        tau.append(tracker.bunch.tau)

    tau_hat, f = compute_synchrotron_frequency(np.array(tau), tracker.T)

    DATA[key] = {
        'phi_hat': ring.h*tracker.omega*tau_hat,
        'mu': 2*np.pi*f/tracker.Omega.real,
    }
```

`sylt.plotting.plot_tune` plots $\mu = \Omega/\Omega_s$ against $\hat{\phi} = h\omega_s\hat{\tau}$ (Fig. 3). In this example, below transition, space charge lowers $\mu$ at small amplitude and transverse motion spreads it; at large amplitude the three models follow the single-particle curve.

<figure>
<img src="/assets/sylt/tune.png" alt="Normalized synchrotron frequency against phase amplitude for SPM, SPM+SC and SPM+SC+TM, with the analytic single-particle curves">
<figcaption>

**Fig. 3.** Normalized synchrotron frequency $\mu = \Omega/\Omega_s$ against phase amplitude $\hat{\phi}$ for SPM, SPM+SC and SPM+SC+TM. Solid curve: exact single-particle result $\pi/[2K(k)]$ with $k = \sin(\hat{\phi}/2)$. Dotted curve: $1 - \hat{\phi}^2/16$.

</figcaption>
</figure>

## References

1. A. J. Laut and A. Lasheen, "Influence of transverse motion on longitudinal space charge in the CERN PS," in *Proc. 64th ICFA Adv. Beam Dyn. Workshop High-Intensity High-Brightness Hadron Beams (HB2021)*, Batavia, IL, USA, 2021, pp. 83–88, doi: [10.18429/JACoW-HB2021-MOP13](https://doi.org/10.18429/JACoW-HB2021-MOP13).
2. A. J. Laut, "Longitudinal space charge modeling in the CERN PS," M.S. thesis, Université Paris-Saclay, France, 2021, CERN-THESIS-2021-276. [Online]. Available: [repository.cern/records/msatz-yn239](https://repository.cern/records/msatz-yn239)
