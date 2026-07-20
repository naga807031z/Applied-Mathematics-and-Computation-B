#!/usr/bin/env python3
import numpy as np
import matplotlib.pyplot as plt

def main():
    mu_neg = np.linspace(-1.0, 0.0, 200)
    mu_pos = np.linspace(0.0, 2.0, 300)

    x_zero_neg = np.zeros_like(mu_neg)
    x_zero_pos = np.zeros_like(mu_pos)
    x_plus = np.sqrt(mu_pos)
    x_minus = -np.sqrt(mu_pos)

    plt.figure(figsize=(8, 5))
    plt.plot(mu_neg, x_zero_neg, linewidth=2.5, label="stable equilibrium")
    plt.plot(mu_pos, x_zero_pos, linestyle="--", linewidth=2.5, label="unstable equilibrium")
    plt.plot(mu_pos, x_plus, linewidth=2.5)
    plt.plot(mu_pos, x_minus, linewidth=2.5)
    plt.axvline(0.0, linestyle=":", linewidth=1.5)
    plt.scatter([0.0], [0.0], zorder=5)
    plt.text(0.05, 0.12, "bifurcation point\nmu = 0")
    plt.text(-0.95, 1.15, "mu < 0:\none stable Morse set\nM0 = {0}")
    plt.text(0.65, -1.55, "mu > 0:\nthree Morse sets\nM0 -> M+\nM0 -> M-")
    plt.title("Parameter change creates a bifurcation in a Morse decomposition")
    plt.xlabel("control parameter mu")
    plt.ylabel("equilibrium state x")
    plt.ylim(-1.7, 1.7)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("bifurcation_morse_decomposition.png", dpi=200)
    print("Saved figure as bifurcation_morse_decomposition.png")

if __name__ == "__main__":
    main()
