#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt


def main():
    """
    This script illustrates an IIT-style example of XOR synergy.

    In this toy system, two binary units A and B jointly determine
    a future unit C by the XOR rule:

        C = A XOR B

    If A and B are considered together, the future state C is perfectly
    specified. However, if only A or only B is considered, C remains
    uncertain. This shows that information can exist at the level of
    the whole pair that is not available from either part alone.
    """

    labels = [
        "Whole system\n(A, B)",
        "Part only\nA",
        "Part only\nB",
        "No information"
    ]

    information_bits = [1.0, 0.0, 0.0, 0.0]

    x = np.arange(len(labels))

    plt.figure(figsize=(8, 5))
    plt.bar(x, information_bits)
    plt.xticks(x, labels)
    plt.ylabel("Information about future C [bits]")
    plt.ylim(0, 1.2)
    plt.title("IIT-style example: XOR synergy")

    for i, value in enumerate(information_bits):
        plt.text(i, value + 0.03, f"{value:.1f}", ha="center")

    plt.tight_layout()
    plt.savefig("iit_xor_synergy.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    main()