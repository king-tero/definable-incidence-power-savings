# How to read the two arguments

The [main text](subsets.pdf) considers arbitrary subsets of definable vertex sets. Its [companion](companion/definable.tex) is Bernardo Quintero's *Zarankiewicz exponents for graphs definable over finite fields*, [version 2.1.0](https://github.com/king-tero/definable-zarankiewicz-exponents/tree/v2.1.0). That paper requires the vertex sets themselves to be definable. Its extremal theorem cannot be applied to arbitrary subsets.

The copy here is a separate, self-contained TeX source for offline consultation. Its twelve section inputs have been expanded, preserving the spacing before the bibliography. It has its own numbering and bibliography and is distributed under the same Apache-2.0 licence. Its PDF is not part of the article on arbitrary subsets.

## Where the companion is used

| Question | Companion result | Role in the present proof |
|---|---|---|
| How can a formula supply a bounded list of witnesses? | [Lemma 3.1](companion/definable.tex#L412) | Appendix B.1 explains the construction. Appendix A extends the counting systems to larger fields. |
| What survives a change of the two vertex spaces? | [Theorem 3.2](companion/definable.tex#L473) and [Section 4](companion/definable.tex#L532) | Section 3 and Appendix B.2 track the surviving edges. The sufficient density condition for Proposition 5.1 of the companion is stronger than the one used here. |
| Why can we vary fewer than $s$ columns independently? | [Theorem 6.2 and Lemma 6.4](companion/definable.tex#L799) | The pair argument is geometric. Equation (3.5) supplies the rectangle count even on thin supports. |
| Why are both degrees at least $2s-2$? | [Proposition 7.2](companion/definable.tex#L987), [Theorem 7.4](companion/definable.tex#L1177) and [Sections 8–10](companion/definable.tex#L1308) | Section 3 uses retained degrees in the moment and repeats the subspace count on a fixed divisor class. The stronger genus bounds of Sections 11–15 are unnecessary. |
| Which actions are possible? | [Theorem 16.1](companion/definable.tex#L2553), [Section 16.4](companion/definable.tex#L2635) and [Section 19.1](companion/definable.tex#L2776) | Section 3 sums collision errors over rows. Appendices B.3–B.4 prove the rational-link estimate and construct its exceptional loci. The projective branch uses the natural action of the simple socle. |
| Which blocks can have simultaneous fixed marks? | [Theorem 21.1](companion/definable.tex#L2948), [Lemma 21.2](companion/definable.tex#L2969) and [Section 24](companion/definable.tex#L3237) | For $M_{12}$ a six-set must avoid a hexad. Lemma 4.2 explains how a single lift cancels the character on all four fixed coordinates. |
| Can the selected list be realised over the ground field? | [Lemma 25.1](companion/definable.tex#L3264), [Proposition 27.1](companion/definable.tex#L3414) and [Proposition 27.3](companion/definable.tex#L3480) | Section 4 constructs a component of a fibre product of marked covers. One Frobenius representative fixes the tuple. No prescribed component needs to carry many rational points. |

## Inputs to the spectral argument

* [Alswek, Theorem 1 and Sections 3–6](https://rstation.ai/problems/math/papers/191/v1) give the dense square-root estimate and the extension-field method. In the sparse setting we first use a bounded power of a walk matrix and then bound every unsigned term of a higher trace.
* [Xu, Theorem 3.5, p. 19](https://arxiv.org/pdf/1709.01663v1#page=19) covers differences of sums of pure lisse trace functions. The second moment is sufficient. The base field and the sheaves stay fixed while the extension degree grows.
* [Wan and Zhang, Corollary 1.1.4, p. 3](https://arxiv.org/pdf/2501.12623v1#page=3) bound the sum of compactly supported Betti numbers by $3(24D+12)^m$ for common zeros of polynomials of degree at most $D$ in $m$ affine coordinates. Applying this directly to the closed systems gives a length bound exponential in walk length. It is uniform in the field.

## Comparisons in Section 1

* [Milojević, Sudakov and Tomon, Theorem 1.3 and Proposition 4.3](https://arxiv.org/abs/2403.08756v1) treat algebraic incidence on arbitrary point sets. Their matching construction requires a balanced forbidden side at least the sum of the two ambient dimensions.
* [Mira Tartarotti, Theorems 1 and 4.1](https://arxiv.org/abs/2610.37532v1) works over function fields. The exponent saving is uniform in the residue field size while the constant can depend on it.
* [Quintero, Section 2, first theorem](https://doi.org/10.5281/zenodo.25534540) assumes smoothness of the projection over the full projective target, including points at infinity. Theorem 2.1 here has a different hypothesis, a pointwise bound on the entries of a fixed walk power.
