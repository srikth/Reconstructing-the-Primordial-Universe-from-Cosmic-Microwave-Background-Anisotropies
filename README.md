# Reconstructing the Primordial Universe from Cosmic Microwave Background Anisotropies

<p align="center">
  <strong>Computational Cosmology | Cosmic Microwave Background | Primordial Perturbations | Inflation | Power Spectrum Reconstruction</strong>
</p>

<p align="center">
  <img src="cmb_primordial.png" alt="CMB temperature angular power spectrum, cosmological parameter posterior, and reconstructed primordial power spectrum" width="100%">
</p>

## Overview

The Cosmic Microwave Background (CMB) provides a fundamental observational window into the early Universe. Its temperature anisotropies encode information about primordial density fluctuations, acoustic oscillations, cosmological parameters, and the initial conditions governing the evolution of large-scale cosmic structure.

This project develops a computational framework to investigate the primordial Universe through simulated CMB temperature anisotropy measurements.

Using the CAMB cosmological Boltzmann code, the framework calculates theoretical unlensed temperature angular power spectra and generates synthetic observations incorporating instrumental noise and cosmic variance.

A two-dimensional likelihood analysis is then performed to recover the primordial scalar amplitude and spectral index. The resulting posterior distribution is used to reconstruct the primordial scalar power spectrum across a range of comoving wavenumbers.

The project connects early-Universe cosmology, CMB physics, numerical Boltzmann calculations, statistical parameter estimation, and primordial perturbation reconstruction.

## Research Objectives

- Model theoretical CMB temperature angular power spectra.
- Investigate the relationship between primordial perturbations and CMB anisotropies.
- Generate simulated CMB observations incorporating instrumental noise and cosmic variance.
- Estimate primordial cosmological parameters using likelihood-based inference.
- Recover the scalar amplitude \(A_s\) and spectral index \(n_s\).
- Investigate parameter correlations and posterior distributions.
- Reconstruct the primordial scalar power spectrum.
- Propagate parameter uncertainties into primordial spectrum predictions.

## 1. Theoretical Framework

### 1.1 Cosmic Microwave Background Anisotropies

The CMB is relic radiation originating from the early Universe, released when photons decoupled from the baryon-photon plasma.

Its temperature anisotropies are conventionally decomposed into spherical harmonics:

\[
\frac{\Delta T(\hat n)}{T_{\mathrm{CMB}}}
=
\sum_{\ell,m}a_{\ell m}Y_{\ell m}(\hat n)
\]

The angular power spectrum is defined by:

\[
C_\ell^{TT}
=
\langle |a_{\ell m}|^2\rangle
\]

The dimensionless-style temperature spectrum commonly displayed is:

\[
D_\ell^{TT}
=
\frac{\ell(\ell+1)}{2\pi}C_\ell^{TT}
\]

where:

- \(\ell\): Angular multipole.
- \(a_{\ell m}\): Spherical harmonic coefficients.
- \(C_\ell^{TT}\): Temperature angular power spectrum.
- \(D_\ell^{TT}\): Rescaled temperature angular power spectrum.

The acoustic peaks encode information about photon-baryon oscillations, primordial perturbations, and the cosmological background.

### 1.2 Primordial Scalar Power Spectrum

The primordial scalar curvature perturbations are described using a power-law parameterization:

\[
\mathcal P_{\mathcal R}(k)
=
A_s
\left(\frac{k}{k_*}\right)^{n_s-1}
\]

where:

- \(A_s\): Primordial scalar amplitude.
- \(n_s\): Scalar spectral index.
- \(k\): Comoving wavenumber.
- \(k_*\): Pivot scale.

The simulation uses:

\[
k_*=0.05\ \mathrm{Mpc}^{-1}
\]

The scalar amplitude determines the overall normalization of the primordial spectrum, while the spectral index determines its scale dependence.

A spectral index of \(n_s=1\) corresponds to a scale-invariant primordial scalar spectrum in this parameterization.

## 2. Cosmological Boltzmann Modelling with CAMB

The project uses CAMB (Code for Anisotropies in the Microwave Background) to calculate theoretical CMB temperature power spectra.

The background cosmological parameters are fixed at:

| Parameter | Value |
|---|---:|
| Hubble constant \(H_0\) | 67.4 km/s/Mpc |
| Physical baryon density \(\Omega_b h^2\) | 0.0224 |
| Physical cold dark matter density \(\Omega_c h^2\) | 0.120 |
| Optical depth \(\tau\) | 0.054 |
| Maximum multipole | 2000 |

The calculation uses unlensed scalar temperature spectra.

Gravitational lensing corrections are disabled to reduce computational cost and isolate the unlensed scalar contribution.

The transfer functions are calculated once and reused while varying the primordial amplitude and spectral index.

This reduces repeated computational work during parameter estimation.

## 3. Synthetic CMB Observation Generation

The simulation generates synthetic temperature power spectrum measurements using a theoretical input model.

The input primordial parameters are:

| Parameter | Input value |
|---|---:|
| Scalar amplitude \(A_s\) | \(2.10\times10^{-9}\) |
| Scalar spectral index \(n_s\) | 0.965 |

### 3.1 Instrumental Noise

The assumed instrumental configuration is:

| Instrument parameter | Value |
|---|---:|
| Sky fraction \(f_{\mathrm{sky}}\) | 0.60 |
| Noise level | 30 µK-arcmin |
| Beam FWHM | 7 arcmin |

The instrumental noise power spectrum is modelled as:

\[
N_\ell=
(\Delta_T)^2
\exp\left[
\frac{\ell(\ell+1)\theta_{\mathrm{FWHM}}^2}
{8\ln 2}
\right]
\]

where \(\Delta_T\) is the noise level converted into radians and \(\theta_{\mathrm{FWHM}}\) is the Gaussian beam width.

### 3.2 Cosmic Variance

The effective number of angular modes is approximated by:

\[
\nu_\ell=(2\ell+1)f_{\mathrm{sky}}
\]

The simulated spectrum uses a chi-square sampling prescription:

\[
\widehat C_\ell^{\,\mathrm{obs}}
=
(C_\ell^{TT}+N_\ell)
\frac{\chi^2_{\nu_\ell}}{\nu_\ell}
\]

This introduces statistical fluctuations representing an idealized cosmic-variance and instrumental-noise model.

A fixed random seed ensures reproducibility.

## 4. Cosmological Parameter Estimation

The analysis estimates two primordial cosmological parameters:

| Parameter | Description | Input value |
|---|---|---:|
| \(A_s\) | Primordial scalar amplitude | \(2.10\times10^{-9}\) |
| \(n_s\) | Scalar spectral index | 0.965 |

### 4.1 Parameter Grid

The likelihood analysis evaluates a two-dimensional grid:

**Scalar amplitude:**

\[
2.06\times10^{-9}
\leq A_s
\leq 2.14\times10^{-9}
\]

**Scalar spectral index:**

\[
0.950\leq n_s\leq0.980
\]

Each parameter contains 31 grid points, producing 961 evaluated parameter combinations.

### 4.2 Likelihood Function

For each parameter combination, CAMB-based theoretical spectra are evaluated and compared with the simulated observations.

The log-likelihood is implemented as:

\[
\ln\mathcal L
=
-\frac12
\sum_\ell
\nu_\ell
\left[
\frac{\widehat C_\ell^{\,\mathrm{obs}}}
{C_\ell^{\mathrm{model}}+N_\ell}
+
\ln(C_\ell^{\mathrm{model}}+N_\ell)
\right]
+\mathrm{constant}
\]

The likelihood is normalized to obtain the discrete posterior distribution:

\[
P(A_s,n_s\mid D)
\propto
\mathcal L(A_s,n_s)
\]

The resulting posterior is marginalized independently over each parameter to calculate its mean and standard deviation.

**Note:** The implementation uses a finite-grid likelihood evaluation rather than an MCMC sampler.

## 5. Primordial Power Spectrum Reconstruction

The primordial scalar spectrum is reconstructed using posterior samples of \(A_s\) and \(n_s\).

\[
\mathcal P_{\mathcal R}(k)
=
A_s
\left(\frac{k}{0.05}\right)^{n_s-1}
\]

The reconstruction covers:

\[
10^{-4}
\lesssim k
\lesssim 0.2\ \mathrm{Mpc}^{-1}
\]

Two hundred parameter combinations are sampled from the normalized posterior distribution.

Each sampled combination generates a possible primordial spectrum realization.

The resulting family of curves illustrates the uncertainty in primordial scalar amplitude and scale dependence.

## 6. Computational Results and Visualizations

### 6.1 CMB Temperature Angular Power Spectrum

The first panel compares the simulated CMB temperature spectrum with the input theoretical model.

It demonstrates:

- Acoustic peak structure.
- Simulated temperature anisotropy measurements.
- Instrumental noise and statistical fluctuations.
- Agreement between the input model and generated observations.

### 6.2 Cosmological Parameter Posterior

The second panel displays the joint posterior distribution of:

\[
(n_s,A_s)
\]

The posterior visualization illustrates:

- Parameter-space probability density.
- Correlations between primordial amplitude and spectral index.
- The original input parameter reference.
- The parameter region supported by the simulated observations.

### 6.3 Reconstructed Primordial Scalar Spectrum

The third panel displays the reconstructed primordial scalar spectrum.

It demonstrates:

- Posterior-derived primordial spectrum realizations.
- Dependence on the scalar amplitude.
- Scale dependence determined by the spectral index.
- Uncertainty propagation across comoving wavenumbers.

### Combined Results

![CMB temperature spectrum, posterior parameter distribution, and reconstructed primordial spectrum](cmb_primordial.png)

The three panels connect simulated CMB observations with primordial parameter estimation and early-Universe spectrum reconstruction.

## 7. Computational Workflow

1. Define background cosmological parameters and primordial input parameters.
2. Initialize CAMB and calculate transfer functions.
3. Generate theoretical unlensed CMB temperature power spectra.
4. Construct instrumental noise and beam contributions.
5. Generate synthetic CMB observations using chi-square sampling.
6. Define the scalar amplitude and spectral-index parameter grids.
7. Calculate model spectra for each spectral-index value.
8. Evaluate the joint likelihood over the parameter grid.
9. Normalize the posterior probability distribution.
10. Calculate marginalized parameter means and uncertainties.
11. Draw posterior samples.
12. Reconstruct the primordial scalar power spectrum.
13. Generate the combined scientific visualization.

## 8. Technology Stack

| Technology | Application |
|---|---|
| Python | Computational implementation |
| NumPy | Numerical calculations and posterior sampling |
| CAMB | Cosmological Boltzmann calculations and CMB spectra |
| Matplotlib | Scientific visualization |

## 9. Installation and Execution

### Requirements

```bash
pip install numpy matplotlib camb
```

### Run the simulation

```bash
python main.py
```

The program calculates the theoretical CMB spectrum, generates synthetic observations, evaluates the posterior distribution, prints the recovered cosmological parameters, and produces the visualization.

### Generated output

```text
cmb_primordial.png
```

## 10. Project Structure

```text
Reconstructing-the-Primordial-Universe-from-Cosmic-Microwave-Background-Anisotropies/
│
├── main.py
├── cmb_primordial.png
└── README.md
```

## 11. Model Assumptions and Limitations

- Uses synthetic CMB observations rather than measurements downloaded from Planck or another CMB survey.
- Assumes a fixed cosmological background.
- Varies only the primordial scalar amplitude and spectral index.
- Uses unlensed scalar temperature power spectra.
- Does not include CMB polarization spectra.
- Uses a simplified sky-fraction approximation for the effective number of angular modes.
- Assumes a Gaussian instrumental beam and specified white-noise level.
- Uses a finite 31 × 31 parameter grid.
- Uses a simplified likelihood without a full observational covariance matrix.
- Does not include foreground contamination or detailed instrumental systematics.
- Does not reconstruct a free-form primordial spectrum; it uses a power-law parameterization.
- Posterior uncertainties are conditional on the fixed background cosmology and assumed synthetic observation model.

The reconstructed curves therefore demonstrate recovery and uncertainty propagation within the implemented simulated framework, rather than observational measurements of the primordial Universe.

## 12. Future Research Directions

Potential extensions include:

- Incorporating real Planck CMB temperature and polarization likelihoods.
- Adding TE and EE polarization spectra.
- Investigating gravitational lensing contributions.
- Including foreground contamination and instrumental systematics.
- Exploring alternative primordial power-spectrum parameterizations.
- Investigating running of the scalar spectral index.
- Studying primordial features and deviations from a power law.
- Implementing MCMC or nested sampling for broader parameter exploration.
- Including additional cosmological parameters and their degeneracies.
- Comparing reconstructed primordial spectra with inflationary theoretical predictions.

## Research Significance

This project connects early-Universe theoretical physics with computational cosmology and statistical parameter estimation.

By combining Boltzmann-based CMB modelling, synthetic anisotropy observations, likelihood evaluation, and primordial scalar spectrum reconstruction, it provides a computational framework for investigating how information about primordial fluctuations is encoded in the observed CMB.

## Author

**Srikanth Shanmugam**

Computational Astrophysics | Cosmology | Theoretical Physics | Early-Universe Physics

- GitHub: https://github.com/srikth
- Portfolio: https://srikth.github.io

---

**Project status:** Completed computational implementation with CAMB-based theoretical spectrum calculations, synthetic CMB observations, two-parameter likelihood estimation, and primordial spectrum reconstruction.

**Scientific qualification:** Results are based on simulated observations and fixed-background cosmological assumptions. They are not observational constraints from the Planck satellite or other CMB experiments.
