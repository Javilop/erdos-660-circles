# A sharp distance bound for convex polyhedra with a rich circle

Javi Lopez · 23 December 2026

[Article](paper.pdf) · [Source](paper.tex) · [Finite checks](checks/cosines.py) · [Lean 4](formal/Basic.lean) · [Public runs](https://github.com/Javilop/erdos-660-circles/actions) · [Case table for the −6 term](CASE-TABLE.md)

This is a partial result on [Erdős #660](https://www.erdosproblems.com/660). The general question asks whether every convex polyhedron with $n$ vertices determines at least $(1-o(1))n/2$ distinct distances.

## What the proof covers

For sufficiently large sets of $n$ points in three-space with no three collinear, the number of distances is at least $n/2-6$ under **any one** of these hypotheses.

- Some circle has at least $n^{9/11+\varepsilon}$ points, for fixed $\varepsilon>0$.
- The points lie on one right circular cylinder and some perpendicular section has at least $n^{7/10+\varepsilon}$ of them.
- At least $C_r\sqrt{n}$ points are on a circle with angle differences in one group of rank at most $r$. In particular these can be vertices of any one regular polygon, even of very large order.

In convex position the only equality examples, up to similarity, have $n=2s+2$ with $60$ dividing $s$. Take two aligned regular $s$-gons of radius one, a unit apart. Add the two points on the axis a distance $(\sqrt{5}-1)/2$ beyond either end. Already at $s=60$ this gives 122 vertices and exactly 55 distances.

Theorem 3 uses a separate hypothesis on coordinates. It gives the same conclusion for arbitrary subsets of spherical grids with rational latitudes and longitudes in turns, with no restriction on the number of latitudes. It also gives a quantitative bound for sparse expressions over a multiplicative group.

The unrestricted problem is not claimed. Neither the additive constant six nor the examples contradict the proposed asymptotic bound.
## Verification

Run the following at the repository root with Python 3.10 or later, Lean 4.36.0, Poppler and either Tectonic or a full TeX Live installation.

```bash
sha256sum --check SHA256SUMS
python3 -B checks/cosines.py
python3 -B checks/case_table.py
python3 -B formal/verify.py
bash checks/build.sh
```

On macOS use `shasum -a 256 -c SHA256SUMS` for the first command.

- The Python program counts the four modular tables of Section 9, verifies the three exact lists of six using cyclotomic polynomials and independently checks the larger set of 96 patterns at order 420. Six altered inputs must be rejected.
- Lean proves that the packed count returns the correct multiplicity, the four bounds on the displayed residue tables, the exceptional-key exclusion, the denominator identities and four modular powers. The [audit](formal/Audit.lean) checks eight statements and their axiom dependencies. The [driver](formal/verify.py) also rejects eight changed statements and invokes a fresh kernel replay. The project imports Std and requires no Mathlib.
- The reductions from geometry to the tables, classification of equality, sparse coordinate theorem and cited mathematical inputs are written proofs. The primality test and the calculation of the exact witnesses are in Python. A successful public run certifies only the listed checks.

## Attribution and license

Javi Lopez directed the project. OpenAI Codex (GPT-6) developed and audited the proofs and prepared the manuscript and code. Claude reviewed the initial large-circle argument and found an error in an early auxiliary denominator, corrected before release. See the [article](paper.pdf) for mathematical references, including the planar results and methods of Yu, Zhou, jeanfelixM and Davis. No independent human review is claimed.

[MIT](LICENSE) for original code and [CC BY 4.0](LICENSE-DATA) for the manuscript, notes and original data. Dependencies retain their own licenses.
