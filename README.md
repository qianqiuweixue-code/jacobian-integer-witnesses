# Minimal integer collision witnesses for the Alpöge–Fable map

**Computational research note · 2026-12-14 · qianqiuweixue-code**

## Abstract

For the known three-dimensional polynomial map announced by Levent Alpöge in July 2026 and credited to Claude Fable, we compute the smallest integer box containing two distinct inputs with equal images. Exact exhaustive enumeration proves that the minimum joint infinity norm of a collision pair is 4. There are exactly two unordered collision pairs in the box of radius 4. This note is a reproducible follow-up, not a new counterexample or a claim of priority.

## 1. Map and determinant

Write $u=1+xy$ and define $F:\mathbb C^3\to\mathbb C^3$ by

$$
\begin{aligned}
P&=u^3z+y^2u(4+3xy),\\
Q&=y+3xu^2z+3xy^2(4+3xy),\\
R&=2x-3x^2y-x^3z.
\end{aligned}
$$

On $u\ne0$, put $a=x/u$. Direct substitution gives

$$Q=y+3aP,\qquad R=2a-a^2y-a^3P.$$

The Jacobian determinant of $(x,y,z)\mapsto(a,y,P)$ is $u$, since $\partial a/\partial x=u^{-2}$ and $\partial P/\partial z=u^3$. The determinant of $(a,y,P)\mapsto(P,Q,R)$ is

$$3P(-a^2)-(2-2ay-3a^2P)=-2(1-ay).$$

The chain rule therefore yields $\det J_F=-2u(1-ay)=-2$. As this is a polynomial identity on a dense open set, it holds everywhere.

## 2. Exact minimum integer radius

For an unordered collision pair $\{v,w\}$, where $v,w\in\mathbb Z^3$, $v\ne w$ and $F(v)=F(w)$, define its radius by $\max(\|v\|_\infty,\|w\|_\infty)$.

**Proposition.** The minimum radius is 4. Exactly two unordered collision pairs lie in $[-4,4]^3\cap\mathbb Z^3$:

| Input 1 | Input 2 | Common image |
|---|---|---|
| (-2, 1, 2) | (0, 1, -4) | (0, 1, 0) |
| (0, -1, -4) | (2, -1, 2) | (0, -1, 0) |

**Proof (finite exhaustive verification).** Enumerate every triple in the integer boxes of radius 3 and 4, evaluating the displayed polynomials using exact Python integers. Group the inputs by image and form every unordered pair within each group. The radius-3 box has 343 inputs and no pairs; the radius-4 box has 729 inputs and the two pairs listed above. As all smaller integer boxes are subsets of the radius-3 box, this establishes the lower bound, and either displayed pair establishes the upper bound. The included script implements the enumeration and assertions. This is a computational proof, not a proof formalized in a proof assistant.

The two pairs are exchanged by the symmetry $F(-x,-y,z)=(P,-Q,-R)$.

## 3. Reproduction

Run with Python 3 (no external packages needed for enumeration):

```bash
python verify.py
```

For an additional independent symbolic determinant calculation:

```bash
python -m pip install sympy
python verify.py --symbolic
```

## 4. Attribution and limitations

- The original polynomial map was announced by Levent Alpöge, who credited Akhil Mathew with prompting the question and Claude Fable with the construction, not the author of this note. See the [original announcement](https://x.com/__alpoge__/status/2079028340955197566) (July 19–20, 2026) and the [independent Isabelle/HOL verification](https://isa-afp.org/entries/Jacobian_Counterexample.html).
- In a subsequent conversation, DeepSeek found the collision $(1,0,2)$ and $(0,6,-142)$ with common image $(2,6,0)$ after being supplied the known map. ChatGPT then found the smaller witnesses, formulated the integer-radius question and produced the exact enumeration and this note at the user's request.
- No claim is made that the radius result is new in the literature. The result concerns this specific map and these coordinates only; it is not an invariant under arbitrary coordinate changes. The two-dimensional Jacobian conjecture is outside the scope of this note.
- This is an AI-assisted, non-peer-reviewed computational note. All enumeration results can be reproduced with the included script.
