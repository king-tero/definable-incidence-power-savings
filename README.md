# Zarankiewicz bounds on arbitrary vertex subsets of definable graphs over finite fields

Bernardo Quintero · 30 December 2026

[Article](subsets.pdf) · [LaTeX source](subsets.tex) · [Proof dependencies](SOURCES.md) · [Finite checks](checks/) · [Citation](CITATION.cff)

Fix a first-order incidence rule between two copies of $\mathbb F_q^4$. Choose any two subsets, with no restriction on how the choices are made. If the induced bipartite graph avoids $K_{4,4}$, it spans $O(q^{27/4})$ edges. The constant may depend on the rule and is uniform in the field, the parameters and the two subsets.

More generally, let $4\le s\le t\le 2s-4$. The vertex sets and incidence relation are given by fixed first-order formulas in the language of rings, with at most $Cq^s$ vertices in each part. If arbitrary vertex subsets span

$$e\ge Lq^{2s-1-2/(s+t)}$$

edges, they contain at least $ce$ pairwise edge-disjoint copies of $K_{s,t}$. Here $L,c>0$ depend on the fixed data. Either orientation is allowed. For $s=t=4$ and ambient scale $n=q^4$ this gives the exponent $27/16$. The unrestricted extremal problem remains open.

## Changes from version 1.1.0

The statements and bounds are unchanged. Appendix B.2 explains the two incidence quotients and the passage to integral cuts. Appendix B.4 gives the algebraicity argument needed to remove the row parameters. The proof of Lemma 4.2 distinguishes the arguments for fibre integrality, the action on blocks and the action within a block. The [guide to the proof](SOURCES.md) locates the inputs in the companion and the spectral references.

## Reading guide

- Sections 1–2 state the packing and spectral theorems. A fixed power of the walk matrix controls the effect of vertex restrictions at the scale of a sparse incidence.
- Sections 3–4 recover the geometric model at vanishing densities and select rational grids. The [companion article](companion/definable.tex) is a separate work. Citations refer to [version 2.1.0](https://github.com/king-tero/definable-zarankiewicz-exponents/tree/v2.1.0). Section 3 adapts its degree arguments to prove $D_P,D_X\ge 2s-2$ with fewer surviving edges. Section 4 proves that one component realises the entire selected list of columns.
- Sections 5–6 show how to move a star in a grid. An exchange of one column supplies a direction in the tangent space. A chain of such moves gives independent endpoints.
- Sections 7–8 count the surviving grids on the chosen subsets and bound the effect of an arbitrary deletion set. Extra columns of the grid carry no subset condition.
- Appendix A proves the spectral theorem. It adapts the extension-field and long-walk argument of [Alswek](https://rstation.ai/problems/math/papers/191/v1) using finite covers, a higher trace moment and [Pillay and Starchenko, Corollary 1.3](https://arxiv.org/abs/1310.7538).
- Appendix B gives the finite-certificate construction, the transfer to thin supports, and the proof of the uniform rational-link estimate in both projective cases.

## Reproduction

From a clean checkout on Linux with CPython 3.12, run

```sh
sha256sum --strict --check SHA256SUMS
python3 -B verify.py
```

The standard-library verifier runs each check with and without Python optimisations and compares the output byte for byte against the corresponding JSON. No network access is needed. The calculations cover examples and finite parameter ranges. The general arguments are mathematical proofs in the two manuscripts. This repository contains no proof-assistant formalisation.

| Script | Scope |
|---|---|
| [walks.py](checks/walks.py) | Exact point-line walk matrices, the obstruction in Example 2.4, and signed and unsigned traces with unequal cells, over four prime fields. |
| [supports.py](checks/supports.py) | Centred pair counts on a labelled incidence and convexity on all binary matrices with five rows and four columns up to row permutations. |
| [exchange.py](checks/exchange.py) | The nonhexad choice in the degree-12 Mathieu action, plus stabilisers, anchor orbits, replacements and prescribed splits in the degree-23 and degree-24 models. Section 6 gives a separate proof using the Witt designs. |
| [motion.py](checks/motion.py) | Local tangent systems for dimensions 4 through 16 in characteristics 2, 3, 5 and 11. Two deficient systems per case check the rank test. |
| [density.py](checks/density.py) | Dimensions, active columns, density exponents and comparison with the classical estimate for all allowed pairs through dimension 160. |

To build the PDF with pdfLaTeX, install the LaTeX base and recommended packages and Latin Modern, then run

```sh
mkdir -p build
for pass in 1 2 3; do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build subsets.tex
done
```

To build the companion separately, run the same loop with `companion/definable.tex` in place of `subsets.tex`. Both builds work offline once TeX is installed.

The distributed PDF is covered by the manifest. Different TeX installations may produce different PDF bytes. The bibliography is part of the article.

## Use of AI

AI assisted in developing and checking the arguments, locating references, preparing the finite checks and editing the manuscript.

[Repository](https://github.com/king-tero/definable-incidence-power-savings) · [Apache-2.0](LICENSE)
