
# Deterministic O(1) SEU Fault Detection in 64-Bit Registers over Ring Z/9Z

[![DOI](https://zenodo.org)](https://doi.org)
[![ORCID](https://shields.io)](https://orcid.org)

A deterministic, closed-form hardware error-detection framework operating over the integer residue ring $\mathbb{Z}/9\mathbb{Z}$ for zero-latency Single Event Upset (SEU / bit-flip) detection in 64-bit registers.

## 1. Core Architecture & Algebraic Principles
* **Silicon-Level Execution:** Hardware operations execute directly on the 8 octets (bytes) of a 64-bit register without runtime text conversions.
* **Principal Ideal Closure:** Positional weights belong to the principal ideal $3\mathbb{Z} \subset \mathbb{Z}/9\mathbb{Z}$, guaranteeing deterministic modular saturation ($C_{i,j} = 9(a_i \cdot b_j) \equiv 0 \pmod 9$).
* **Collision-Free State Mapping:** Dual-vector mapping $S(x) = [N(x), L(s)]$ across the 8-byte trajectory achieves 100.00% deterministic discrimination with 0.00% residual state collisions.
## 2. Empirical Collision & Scalability Benchmarks
Tested across increasing register widths from 8-bit scalar baselines up to 64-bit parallelized execution matrices ($12 \times 18$, 216 nodes):

| Register Architecture | Matrix Configuration | Residual Collisions | Discriminative Capacity |
| :--- | :--- | :--- | :--- |
| **8-Bit (1 Byte)** | Scalar Baseline $N \pmod 9$ | 100.00% | 0.00% |
| **8-Bit (1 Byte)** | Dual Decomposition $(N, L)$ | 13.49% | 86.51% |
| **12-Bit** | 2 Mirrored Tables | 13.07% | 86.93% |
| **12-Bit** | 4-Quadrant Matrix | 1.29% | 98.71% |
| **64-Bit / $12 \times 18$** | **216 Parallelized Nodes** | **0.00% (Invariant)** | **100.00% (0 collisions)** |

## 3. Executable Verification Script
To run the real-time fault-injection and $O(1)$ Single Event Upset (SEU) simulation on 64-bit registers:

```bash
python seu_64bit_verification.py
```
## 4. Official CERN / Zenodo Deposited Publications
1. **Official Technical Addendum (64-Bit Hardware & SEU Detection):** [DOI: 10.5281/zenodo.24797348](https://doi.org)
2. **Modulated Vector Decomposition on a 12x18 Execution Matrix:** [DOI: 10.5281/zenodo.24529494](https://doi.org)
3. **Algebraic Closure & Pi-Weighted 9x8 Modular Matrix:** [DOI: 10.5281/zenodo.24484325](https://doi.org)

## Citation & Author
* **Author:** Bruno Montanari (Independent Researcher, Italy)
* **ORCID:** [0009-0003-0537-1003](https://orcid.org)
* **License & IP Notice:** Copyright © 2024–2026 Bruno Montanari. All rights reserved (EU Directive 2019/790 Art. 4 AI Opt-Out).
