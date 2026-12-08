# B · Basic Algorithmic Number Theory

[Authors’ third-edition contents](https://www.cs.umd.edu/~jkatz/imc/toc-preface-3rd.pdf)

## B.1 Work with integer representations

An arithmetic cost claim must name the bit lengths of arguments. A giant integer comparison or product is not necessarily the same unit operation as arithmetic on a machine word.

### B.1.1 Use quotient and remainder as a contract

For positive divisor d, a remainder convention can require 0≤r<d and x=qd+r. Check languages' handling of negative operands before treating percent/remainder as mathematical modulo.

### B.1.2 Express common factors using an invariant

The Euclidean recurrence preserves gcd when (a,b) is replaced by (b,a mod b). For a benign example gcd(30,18)=6, and 6=2·18−30 is a Bézout identity that also witnesses the greatest common divisor.

## B.2 Distinguish residues from representative integers

Integers differing by a multiple of m represent the same residue modulo m. Adding or multiplying residues is well-defined, but ordinary ordering of their representative integers is not a ring property.

### B.2.1 Reduce during calculations without changing the residue

If a≡b and c≡d modulo m, then a+c≡b+d and ac≡bd. Intermediate reduction can simplify computation, but fixed-width code must still avoid overflow before reduction.

### B.2.2 Identify the prerequisite for an inverse

An element has a multiplicative inverse modulo m exactly when it is coprime to m. For example, 4·3≡1 modulo 11; no multiple of 4 can be congruent to 1 modulo 8.

### B.2.3 Compute an ordinary power with bounded intermediates

In public modular arithmetic, exponent bits permit repeated squaring and accumulation. For instance, 3²≡2 modulo 7, so 3⁴≡4. This is a math example; real secret-dependent operations need reviewed libraries.

### B.2.4 Understand an alternate residue representation

Montgomery arithmetic represents values with a factor chosen to make repeated modular products efficient; the representation and final conversion are part of the contract. Use vetted implementations where machine arithmetic and timing properties matter.

### B.2.5 Preserve uniformity on the intended space

Mapping uniform integers into a smaller group by taking a remainder yields bias when the domains do not fit evenly. Use a reviewed sampler for the precise domain, not a generic conversion that silently changes the distribution.

## B.3 Distinguish a group from one of its subgroups

A generator covers the specified cyclic group under repeated group operations. An element can have smaller order and enumerate only a proper subgroup; naming the ambient group is essential.

### B.3.1 Reason about order on small examples

In addition modulo 8, repeated addition of 2 reaches only {0,2,4,6}; its order is four. Adding 3 instead visits every residue because 3 is coprime to 8.

### B.3.2 Use order information to validate design assumptions

Known group structure can support efficient generator certification in an appropriate public model. A few distinct observed values do not establish full group coverage; for deployment use proven groups and approved parameters.

## Original practice check

A service treats x/a as multiplying by a modular inverse. Is that always defined modulo 12? **Answer:** No. It is defined only if gcd(a,12)=1. A shared factor makes an inverse impossible.
