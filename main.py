
import numpy as np
import matplotlib.pyplot as plt
import camb

rng = np.random.default_rng(1)
LMAX, FSKY = 2000, 0.6
NOISE_UK_ARCMIN, BEAM_ARCMIN = 30.0, 7.0
AS_TRUE, NS_TRUE = 2.1e-9, 0.965
ELL = np.arange(2, LMAX + 1)

pars = camb.set_params(H0=67.4, ombh2=0.0224, omch2=0.120, tau=0.054,
                       As=AS_TRUE, ns=NS_TRUE, lmax=LMAX + 300)
pars.DoLensing = False                    # much faster; unlensed spectra only
transfers = camb.get_transfer_functions(pars)


def theory(a_s, n_s):
    """Unlensed TT spectrum C_l in uK^2, reusing the transfer functions."""
    power = camb.InitialPowerLaw()
    power.set_params(As=a_s, ns=n_s)
    transfers.power_spectra_from_transfer(power)
    cl = transfers.get_cmb_power_spectra(CMB_unit="muK", raw_cl=True)
    return cl["unlensed_scalar"][2:LMAX + 1, 0]


def main():
    arcmin = np.pi / 180 / 60
    noise = (NOISE_UK_ARCMIN * arcmin)**2 * np.exp(
        ELL * (ELL + 1) * (BEAM_ARCMIN * arcmin)**2 / (8 * np.log(2)))
    nu = (2 * ELL + 1) * FSKY                        # effective modes
    data = (theory(AS_TRUE, NS_TRUE) + noise) * rng.chisquare(nu) / nu

    amps = np.linspace(2.06e-9, 2.14e-9, 31)
    tilts = np.linspace(0.950, 0.980, 31)
    logl = np.empty((amps.size, tilts.size))
    # C_l is proportional to A_s, so only n_s needs a new calculation
    for j, n in enumerate(tilts):
        base = theory(AS_TRUE, n)
        for i, a in enumerate(amps):
            model = base * a / AS_TRUE + noise
            logl[i, j] = -0.5 * np.sum(nu * (data / model + np.log(model)))
    post = np.exp(logl - logl.max())
    post /= post.sum()

    for name, grid, marg, true, unit in (
            ("A_s (1e-9)", amps * 1e9, post.sum(axis=1), AS_TRUE * 1e9, ""),
            ("n_s", tilts, post.sum(axis=0), NS_TRUE, "")):
        mean = np.sum(grid * marg)
        sd = np.sqrt(np.sum((grid - mean)**2 * marg))
        print(f"{name:11s} true {true:.4f}   recovered {mean:.4f} +/- {sd:.4f}{unit}")

    fig, ax = plt.subplots(1, 3, figsize=(17, 4.5))
    d_l = ELL * (ELL + 1) / (2 * np.pi)
    ax[0].plot(ELL, d_l * (data - noise), ".", ms=2, label="simulated data")
    ax[0].plot(ELL, d_l * theory(AS_TRUE, NS_TRUE), label="input model")
    ax[0].set(xlabel="Multipole l", ylabel="D_l (µK²)", title="TT spectrum")
    ax[0].legend()
    ax[1].contourf(tilts, amps * 1e9, post, 20)
    ax[1].plot(NS_TRUE, AS_TRUE * 1e9, "w+", ms=12)
    ax[1].set(xlabel="n_s", ylabel="A_s (1e-9)", title="Posterior")
    k = np.logspace(-4, -0.7, 200)
    idx = rng.choice(post.size, 200, p=post.ravel())
    for i, j in zip(*np.unravel_index(idx, post.shape)):
        ax[2].loglog(k, amps[i] * (k / 0.05)**(tilts[j] - 1), color="C0", alpha=0.05)
    ax[2].set(xlabel="k (1/Mpc)", ylabel="P(k)", title="Reconstructed primordial spectrum")
    fig.tight_layout()
    fig.savefig("cmb_primordial.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
