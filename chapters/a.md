# A · Mathematical Background

[Authors’ third-edition contents](https://www.cs.umd.edu/~jkatz/imc/toc-preface-3rd.pdf)

## A.1 Keep bounds and equalities distinct

Use algebraic identities for exact transformations and inequalities for one-sided claims. For example, the union bound gives P(E∪F)≤P(E)+P(F) with no independence assumption; equality need not hold.

## A.2 State what tends to infinity

Asymptotic notation suppresses constants under a limiting variable. Polynomial in bit length does not mean polynomial in the represented number: integers as large as 2^n fit into roughly n bits.

## A.3 State conditioning and dependence

Zero-probability conditions need special care. When a measurement depends on a shared calibration parameter, two observations can be dependent marginally even if independent conditional on the parameter.

## A.4 Count possible pairs, not only draws

Independent uniform draws from M categories create k(k−1)/2 possible equal pairs after k draws. The chance of at least one repetition is bounded above by k(k−1)/(2M); this approximation is useful for random identifier design only in its stated regime.

## A.5 Identify when division is available

A finite field has inverses for all nonzero elements, not just well-defined addition and multiplication. Modulo a prime, these operations form a field; modulo 8, the product 2·4 equals zero despite both factors being nonzero.

## Original practice check

Can an event probability upper bound be used as an exact frequency prediction? **Answer:** No. For a union, the bound can overcount overlap; compare it with a model or measurement suited to the decision.
