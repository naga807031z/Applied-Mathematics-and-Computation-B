#!/usr/bin/env python3
import math
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

OUT_DIR = Path("results")

def binary_entropy(p):
    p_arr = np.asarray(p, dtype=float)
    p_safe = np.clip(p_arr, 1e-12, 1.0 - 1e-12)
    h = -(p_safe * np.log2(p_safe) + (1.0 - p_safe) * np.log2(1.0 - p_safe))
    if np.isscalar(p):
        return float(h)
    return h

def fig1():
    eps = np.linspace(0.0, 0.5, 300)
    info = 1.0 - binary_entropy(eps)
    plt.figure(figsize=(7, 4.8))
    plt.plot(eps, info, linewidth=2.5)
    plt.xlabel("observation noise epsilon")
    plt.ylabel("mutual information I(S;Y) [bits]")
    plt.title("Information decreases when states become harder to distinguish")
    plt.ylim(-0.03, 1.05)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig1_noise_information.png", dpi=200)
    plt.close()

def fig2():
    theta = np.linspace(0.0, math.pi, 400)
    p0_pure = 0.5 * (np.cos(theta) + np.sin(theta)) ** 2
    entropy_pure = binary_entropy(p0_pure)
    entropy_mixed = binary_entropy(np.full_like(theta, 0.5))
    degrees = theta * 180.0 / math.pi
    plt.figure(figsize=(7, 4.8))
    plt.plot(degrees, entropy_pure, linewidth=2.5, label="pure state |+><+|")
    plt.plot(degrees, entropy_mixed, linestyle="--", linewidth=2.5, label="mixed state I/2")
    plt.xlabel("measurement angle theta [degrees]")
    plt.ylabel("measurement entropy H(Y) [bits]")
    plt.title("The same state can look different under different questions")
    plt.ylim(-0.03, 1.05)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig2_measurement_dependence.png", dpi=200)
    plt.close()

def mutual_information_discrete(joint):
    joint = np.asarray(joint, dtype=float)
    px = joint.sum(axis=1)
    py = joint.sum(axis=0)
    info = 0.0
    for i in range(joint.shape[0]):
        for j in range(joint.shape[1]):
            if joint[i, j] > 0 and px[i] > 0 and py[j] > 0:
                info += joint[i, j] * math.log2(joint[i, j] / (px[i] * py[j]))
    return info

def fig3():
    states = [(0, 0), (0, 1), (1, 0), (1, 1)]
    prob = 0.25
    joint_ab_c = np.zeros((4, 2))
    joint_a_c = np.zeros((2, 2))
    joint_b_c = np.zeros((2, 2))
    for idx, (a, b) in enumerate(states):
        c = a ^ b
        joint_ab_c[idx, c] += prob
        joint_a_c[a, c] += prob
        joint_b_c[b, c] += prob
    values = [
        mutual_information_discrete(joint_ab_c),
        mutual_information_discrete(joint_a_c),
        mutual_information_discrete(joint_b_c),
    ]
    labels = ["whole pair\n(A,B)", "part only\nA", "part only\nB"]
    positions = np.arange(len(labels))
    plt.figure(figsize=(7, 4.8))
    plt.bar(positions, values)
    plt.xticks(positions, labels)
    plt.ylabel("mutual information about C [bits]")
    plt.title("XOR: information appears at the level of the whole")
    plt.ylim(0.0, 1.15)
    for i, value in enumerate(values):
        plt.text(i, value + 0.03, f"{value:.1f}", ha="center")
    plt.grid(True, axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig3_xor_integrated_information.png", dpi=200)
    plt.close()

def main():
    OUT_DIR.mkdir(exist_ok=True)
    fig1()
    fig2()
    fig3()
    print("Generated figures:")
    for image in sorted(OUT_DIR.glob("*.png")):
        print(" -", image)

if __name__ == "__main__":
    main()
