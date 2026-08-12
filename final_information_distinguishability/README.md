# Information as Operational Distinguishability

**Name:** NAGAMACHI SATOSHI

## Overview

My idea is that **information is the ability of a state to make distinguishable differences under allowed questions or observations**.

A state does not contain information in isolation. It becomes informative when it changes what can be predicted, distinguished, or ruled out. This view connects several topics covered in the lectures: Shannon entropy, quantum density operators, integrated information, and cryptographic indistinguishability.

This project implements three small Python examples to illustrate this idea.

## Mathematical formulation

Let \(X\) be a hidden state and let \(Q\) be an allowed question, observation, or measurement. The answer is a random variable \(Y_Q\) with conditional distribution

\[
P(Y_Q=y \mid X=x).
\]

I define the information available through question \(Q\) as

\[
I_Q(X;Y)=H(Y_Q)-H(Y_Q\mid X),
\]

where \(H\) is Shannon entropy. This measures how much the observation reduces uncertainty about the state.

If there are multiple allowed questions \(\mathcal{Q}\), I define the operational information as

\[
\mathcal{I}(X;\mathcal{Q})
=
\sum_{Q\in\mathcal{Q}} w_Q I_Q(X;Y_Q),
\]

where \(w_Q\ge 0\) and \(\sum_Q w_Q=1\). Thus, information depends not only on the system but also on which distinctions are operationally available.

This is consistent with the quantum information lecture: a density operator \(\rho\) determines probabilities for all possible measurements, and von Neumann entropy

\[
S(\rho)=-\mathrm{Tr}(\rho\log_2\rho)
\]

depends only on the spectrum of \(\rho\), not on an arbitrary preparation description.

## How to run

Create and activate a virtual environment. For example, using conda:

```bash
conda create -n final_info python=3.14 -y
conda activate final_info
conda install numpy matplotlib -y
```

Then run:

```bash
python operational_distinguishability.py
```

The script creates a folder named `results` and saves the figures there.

Expected output files:

```text
results/fig1_noise_information.png
results/fig2_measurement_dependence.png
results/fig3_xor_integrated_information.png
```

## Files

- `operational_distinguishability.py`: main Python script.
- `results/fig1_noise_information.png`: binary noisy observation example.
- `results/fig2_measurement_dependence.png`: measurement-dependent entropy example.
- `results/fig3_xor_integrated_information.png`: XOR integrated information example.

## Example 1: Shannon information and noisy distinguishability

The first example considers a binary hidden state

\[
S\in\{0,1\}
\]

observed through a noisy channel:

\[
P(Y=S)=1-\epsilon,\qquad P(Y\ne S)=\epsilon.
\]

For a uniform prior, the mutual information is

\[
I(S;Y)=1-h_2(\epsilon),
\]

where

\[
h_2(\epsilon)
=
-\epsilon\log_2\epsilon-(1-\epsilon)\log_2(1-\epsilon).
\]

When \(\epsilon=0\), the observation perfectly distinguishes the state and the information is 1 bit. When \(\epsilon=1/2\), the observation is random and the information becomes 0 bits.

![Noise information](results/fig1_noise_information.png)

## Example 2: Measurement questions matter

The second example is inspired by the quantum information lecture. A pure state and a maximally mixed state can behave differently depending on the measurement question.

The script compares the pure state

\[
\rho_+ = |+\rangle\langle+|
\]

with the maximally mixed state

\[
\rho_{\mathrm{mix}}=\frac{1}{2}I.
\]

The measurement basis is rotated by an angle \(\theta\). For the pure state, the measurement entropy changes with \(\theta\). For the maximally mixed state, the entropy remains 1 bit for every basis.

This illustrates why a quantum state cannot be reduced to one classical probability distribution. A quantum state defines the probability distribution for every possible measurement.

![Measurement dependence](results/fig2_measurement_dependence.png)

## Example 3: XOR and integrated information

The third example uses

\[
C=A\oplus B,
\]

where \(A\) and \(B\) are independent fair bits.

The whole pair \((A,B)\) completely determines \(C\), so

\[
I(C;(A,B))=1.
\]

However, each part alone gives no information about \(C\):

\[
I(C;A)=0,\qquad I(C;B)=0.
\]

This means the information exists at the level of the whole pair, not at the level of either independent part. This connects to the lecture on integrated information: cutting a system can destroy information that was present in the whole.

![XOR integrated information](results/fig3_xor_integrated_information.png)

## Discussion

These examples support the idea that information should be understood as operational distinguishability.

In the first example, distinguishability decreases as noise increases. The hidden state has not changed, but the observation loses the ability to separate the alternatives. Therefore, the available information decreases.

In the second example, the same quantum state can produce different entropy values under different measurements. This shows that information depends on the question asked. However, von Neumann entropy is special because it depends only on the density operator's spectrum. It removes the arbitrary choice of measurement basis and preparation decomposition.

In the third example, information is not always located in single components. The output of XOR cannot be inferred from \(A\) alone or \(B\) alone, but it can be inferred from the pair. This is a minimal example of integrated information: the whole has distinguishability that disappears when the system is cut.

My conclusion is that information is not merely data or symbols. It is a mathematically describable relation between states, observations, and possible alternatives. A system is informative when its state changes the probabilities of possible observations, futures, or distinctions available to an observer or to the system itself.

## Conclusion

My formulation is:

\[
\text{Information} = \text{distinguishable constraint on possible alternatives under allowed questions.}
\]

This viewpoint includes Shannon information as uncertainty reduction, quantum information as measurement-dependent prediction from \(\rho\), and integrated information as distinguishability that belongs to the whole rather than to separable parts.
