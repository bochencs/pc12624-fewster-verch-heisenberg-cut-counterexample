# PC-12624: An FV Instrument Whose First Probe Cannot Be Measured by a Second One

Complete negative solution (counterexample) to the universal instrument movability question of **PC-12624** (*Universality of the movable Fewster–Verch Heisenberg cut across FV-realizable quantum field measurements*, posed by Mandrysch and Navascués, `arXiv:2411.13605`).

## Summary of Main Results

Working in the spatial von Neumann algebra formulation of Mandrysch and Navascués (`arXiv:2411.13605`, §§2 and 4) with the compatible exterior identifications of Fewster and Verch (`arXiv:1810.06512`, (3.1)–(3.2)), obeying isotony, time-slice, Einstein causality, and the Haag property on a connected globally hyperbolic strip $M = (-1, 1) \times \mathbb{R}$:

1. **Main Theorem (`cut.md`, §§1–6)**:
   - Constructs an explicit binary instrument $\mathcal{I} \in I_1$ (using two spacelike separated stationary worldlines, a free-group left/right regular representation probe on $\ell^2(G)$, vector state preparation $\delta_e$, commuting pulse unitaries $W_A, W_B$, and a late-band binary projection $D$) that does **not** belong to $\overline{I_2}$ — even if sequential convergence of approximating two-stage instruments is weakened from pointwise strong-operator convergence to pointwise weak-operator convergence.
   - The proof combines: (a) a mixed exterior localization $R = R_A \cup F_B$ yielding normal spatial factorization and uniform finite-rank compression (Lemma 2); (b) a Hilbert-space inner-product factorization bound for any competing two-stage scheme; and (c) a cardinality obstruction (Lemma 1) showing that the $2^{\mathfrak{c}} \times \mathfrak{c}$ membership matrix $H(s, t) = \mathbf{1}_{\{t \in s\}}$ ($s \in \mathcal{P}(J)$, $|J| = \mathfrak{c}$) cannot arise as a pointwise limit of a sequence of Hilbert-space factorizations.
   - The same argument also rules out pointwise sequential approximation by any fixed longer chain $I_n$, and shows that the local probe effect $D$ lies outside the sequential weak closure of $M_1$ on the group theory.
2. **Separable-space norm separation & topology distinction (`cut.md`, §§7–8)**:
   - On separable spaces ($S = J = \mathbb{N}$, $H(s, t) = \mathbf{1}_{\{s \le t\}}$), proves a strict uniform-norm separation $\max_{j=1,2}\|\mathcal{J}_j - \mathcal{I}_j\| \ge 1/(10 + 4\sqrt{2}) > 1/16$ from every two-stage instrument $\mathcal{J} \in I_2$ (and exact distance $1/2$ from $M_1$ for the local probe effect $D$), while explicitly constructing finite-group record probes over $\mathbb{F}_3^m \times M_m(\mathbb{F}_3)$ that achieve pointwise strong convergence for the separable example (and directed-net convergence for the uncountable example), pinpointing the exact role of sequential convergence and nonseparable spaces.
   - Section 7 clarifies explicitly that the underlying POVM of $\mathcal{I}$ is itself movable via local swaps, so the obstruction is genuinely an instrument / state-update obstruction, and that the POVM-only universality question for $M_1$ on arbitrary targets remains separate.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` (`paper/main.tex`): Complete self-contained manuscript.
- `cut.md`: Complete proof source in Markdown.
- `scripts/check_records.py`: Exact finite verification of the $\mathbb{F}_3^m \times M_m(\mathbb{F}_3)$ record group, associativity, and `178,508` branch matrix coefficients for $m = 2, \ldots, 12$ (and the bound $1/(10+4\sqrt{2}) > 1/16$).
- `AI_TRAJECTORY.md` and `trace/session_trace.jsonl`: Sanitized AI derivation and independent verification trajectory.
- `CITATION.cff` and `SHA256SUMS`: Citation metadata and SHA-256 integrity manifest.

## Reproducibility

```bash
python3 scripts/check_records.py
shasum -a 256 -c SHA256SUMS
```
