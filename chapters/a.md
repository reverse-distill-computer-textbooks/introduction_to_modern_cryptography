# A · Mathematical Background

[Authors’ third-edition contents](https://www.cs.umd.edu/~jkatz/imc/toc-preface-3rd.pdf)

This appendix gathers the elementary mathematics the main chapters use constantly: a handful of inequalities, asymptotic notation (including negligible functions), discrete probability, the birthday bound, and finite fields. Each item below is stated precisely, proved where an exam could ask for a proof, and tied to where it is used.

## Learning outcomes

- Use the inequalities 1 − x ≤ e^{−x} and e^{−x} ≤ 1 − x/2 (for 0 ≤ x ≤ 1) and the union bound, and say which direction each one gives.
- Read and prove statements in O, Ω, Θ, o, ω notation; decide whether a function is polynomial or negligible, measuring everything in the input *length*.
- Compute conditional probabilities, apply Bayes' rule and the law of total probability, use linearity of expectation, and bound tails with Markov's inequality.
- State and prove both the upper and the lower birthday bounds, and apply them to hash collisions and repeated nonces/IVs.
- Define a field, explain why ℤ_p is a field and ℤ_m (m composite) is not, and multiply and invert in a small field GF(2^k).

## A.1 Keep bounds and equalities distinct

Topic: **useful identities and inequalities**.

Use algebraic identities for exact transformations and inequalities for one-sided claims. For example, the union bound gives P(E∪F)≤P(E)+P(F) with no independence assumption; equality need not hold.

Identities worth knowing by heart:

```text
Binomial theorem:      (x + y)^n = Σ_{i=0}^{n} C(n, i) x^i y^{n−i},   C(n, i) = n! / (i!(n−i)!)
Arithmetic series:     Σ_{i=1}^{n} i = n(n+1)/2       (so Σ_{i=1}^{q−1} i = q(q−1)/2, used in A.4)
Geometric series:      Σ_{i=0}^{n−1} r^i = (r^n − 1)/(r − 1)   for r ≠ 1;  Σ_{i≥0} r^i = 1/(1 − r) for |r| < 1
```

Inequalities:

1. **For all real x: 1 − x ≤ e^{−x}.** Proof: let h(x) = e^{−x} − (1 − x). Then h(0) = 0 and h'(x) = 1 − e^{−x}, which is negative for x < 0 and positive for x > 0, so h has its minimum 0 at x = 0. (Equivalently, e^{−x} is convex and 1 − x is its tangent line at 0.)
2. **For 0 ≤ x ≤ 1: e^{−x} ≤ 1 − (1 − 1/e)·x ≤ 1 − x/2.** Proof: e^{−x} is convex, so on [0, 1] it lies below the chord joining (0, 1) and (1, 1/e), which is the line 1 − (1 − 1/e)x. Since 1 − 1/e ≈ 0.632 ≥ 1/2, the second inequality follows. Check at x = 0.3: e^{−0.3} ≈ 0.741 ≤ 0.810 ≤ 0.85.
3. **Bernoulli / union-style bound: (1 − p)^q ≥ 1 − qp for 0 ≤ p ≤ 1 and integer q ≥ 0.** (Induction on q, or the union bound applied to q independent events of probability p.) Together with (1) this sandwiches the probability that at least one of q independent trials with success p succeeds: 1 − e^{−qp} ≤ 1 − (1 − p)^q ≤ qp.

How they are used: the upper bound qp (union bound) shows an adversary's success is small; the lower bound via e^{−x} shows an attack really does succeed with noticeable probability (birthday attack, brute force).

## A.2 State what tends to infinity

Topic: **asymptotic notation**, plus polynomial and negligible functions.

Asymptotic notation suppresses constants under a limiting variable. Polynomial in bit length does not mean polynomial in the represented number: integers as large as 2^n fit into roughly n bits.

Definitions, for functions f, g from ℕ to the non-negative reals:

```text
f = O(g)   ⇔  ∃ c > 0, n₀ such that f(n) ≤ c·g(n) for all n ≥ n₀      (f grows at most like g)
f = Ω(g)   ⇔  g = O(f)                                                   (at least like g)
f = Θ(g)   ⇔  f = O(g) and f = Ω(g)                                      (same rate)
f = o(g)   ⇔  lim f(n)/g(n) = 0      (for every c > 0, eventually f(n) < c·g(n))
f = ω(g)   ⇔  g = o(f)
```

Notes: "f = O(g)" is an abuse of notation for "f belongs to the class O(g)"; it is not symmetric. O(1) means bounded by a constant. Logarithm bases do not matter inside O(·) because log_a n = log_b n / log_b a.

**Polynomial and negligible.** f is *polynomial* (polynomially bounded) if f(n) = O(n^c) for some constant c. f is *negligible* if for every polynomial p there is an N with f(n) < 1/p(n) for all n > N; equivalently, f(n) = o(n^{−c}) for every constant c. Basic closure facts (used in nearly every reduction):

- negl₁ + negl₂ is negligible;
- p(n)·negl(n) is negligible for any polynomial p, so a PPT adversary repeating a negligible-probability attack polynomially many times still succeeds with negligible probability;
- 1/p(n) for a polynomial p is *not* negligible ("noticeable").

Examples: 2^{−n}, 2^{−√n} and n^{−log n} = 2^{−(log n)²} are negligible; n^{−100} is not. A function that equals 1/n for even n and 2^{−n} for odd n is not negligible: the definition needs the bound for *all* large n.

**Measure in the input length.** Security parameter n and algorithm running times refer to the length of the input. A number N has length ‖N‖ = ⌊log₂ N⌋ + 1 ≈ n bits. Trial division up to √N takes about 2^{n/2} steps: exponential in n even though "√N" sounds tame. Conversely, modular exponentiation costs O(n) multiplications, polynomial in n (appendix B).

**Worked example 1.** Show f(n) = 3n³ + 5n log n + 7 is Θ(n³) and that 2^n is not O(n^c) for any c.

```text
Upper: for n ≥ 1, 5n log₂ n ≤ 5n³ and 7 ≤ 7n³, so f(n) ≤ 15n³: take c = 15, n₀ = 1.
Lower: f(n) ≥ 3n³ for n ≥ 1, so n³ = O(f).  Hence f = Θ(n³).
2^n vs n^c: n^c / 2^n = 2^{c log₂ n − n} → 0 because c log₂ n − n → −∞;  so n^c = o(2^n),
which rules out 2^n ≤ C·n^c for all large n.
```

## A.3 State conditioning and dependence

Topic: **basic discrete probability**.

Zero-probability conditions need special care. When a measurement depends on a shared calibration parameter, two observations can be dependent marginally even if independent conditional on the parameter.

Definitions and rules (finite or countable sample spaces):

```text
Conditional probability:  Pr[A | B] = Pr[A ∧ B] / Pr[B]        (defined only if Pr[B] > 0)
Product rule:             Pr[A ∧ B] = Pr[A | B]·Pr[B]
Total probability:        Pr[A] = Pr[A | B]·Pr[B] + Pr[A | ¬B]·Pr[¬B]
Bayes:                    Pr[B | A] = Pr[A | B]·Pr[B] / Pr[A]
Independence:             Pr[A ∧ B] = Pr[A]·Pr[B]  (equivalently Pr[A | B] = Pr[A] when Pr[B] > 0)
Union bound:              Pr[∪ᵢ Eᵢ] ≤ Σᵢ Pr[Eᵢ]         (always; no independence needed)
Complement:               Pr[¬A] = 1 − Pr[A]
```

Cryptographic proofs use two consequences again and again:

- **Splitting on a bad event.** Pr[A] = Pr[A ∧ ¬Bad] + Pr[A ∧ Bad] ≤ Pr[A ∧ ¬Bad] + Pr[Bad]. You show Bad has negligible probability, then analyse A assuming Bad does not occur.
- **Total probability on the challenge bit.** In an indistinguishability experiment Pr[b' = b] = 1/2·Pr[b' = 0 | b = 0] + 1/2·Pr[b' = 1 | b = 1], which converts a guessing probability into a distinguishing gap: Pr[b' = b] − 1/2 = 1/2·(Pr[b' = 1 | b = 1] − Pr[b' = 1 | b = 0]).

*Pairwise vs mutual independence.* Events E₁, …, E_k are mutually independent if Pr[∧_{i∈S} Eᵢ] = Π_{i∈S} Pr[Eᵢ] for every subset S. Pairwise independence is weaker: with two uniform bits x, y and z = x ⊕ y, any two of x, y, z are independent but the three are not (z is determined by x and y).

**Random variables and expectation.** A random variable X maps outcomes to numbers; E[X] = Σ_x x·Pr[X = x]. Facts:

- *Linearity:* E[X + Y] = E[X] + E[Y] always, even for dependent X, Y. (E[XY] = E[X]E[Y] needs independence.)
- *Indicator trick:* if X counts how many of the events E₁, …, E_k occur, E[X] = Σ Pr[Eᵢ].
- *Markov's inequality:* for X ≥ 0 and a > 0, Pr[X ≥ a] ≤ E[X]/a. Used to turn an expected running time into a strict bound ("run for twice the expected time; you finish with probability ≥ 1/2").
- *Geometric trials:* repeating independent trials that succeed with probability p until the first success takes 1/p trials in expectation, and t trials all fail with probability (1 − p)^t ≤ e^{−pt}. (Used for sampling primes and group elements, appendix B.)
- *Companion material:* Chebyshev, Pr[|X − E[X]| ≥ a] ≤ Var[X]/a², and Chernoff bounds give that the majority of many independent noticeable-advantage guesses is right except with exponentially small probability; this is how "amplification" arguments work.

**Worked example 2 (Bayes).** A detector flags a ciphertext as "malformed" with probability 0.99 when it is malformed and 0.05 when it is fine; 1% of ciphertexts are malformed. What is Pr[malformed | flagged]?

```text
Pr[flag] = 0.99·0.01 + 0.05·0.99 = 0.0099 + 0.0495 = 0.0594
Pr[malformed | flag] = 0.0099 / 0.0594 = 1/6 ≈ 0.167
```

Most flags are false alarms because the prior is small; mixing up Pr[A | B] and Pr[B | A] is a classic error.

## A.4 Count possible pairs, not only draws

Topic: **the birthday problem**.

Independent uniform draws from M categories create k(k−1)/2 possible equal pairs after k draws. The chance of at least one repetition is bounded above by k(k−1)/(2M); this approximation is useful for random identifier design only in its stated regime.

Setup in the book's usual letters: throw q balls independently and uniformly into N bins (equivalently, choose q uniform values y₁, …, y_q from a set of size N). Let coll(q, N) be the probability that two balls land in the same bin.

**Theorem (upper bound).** coll(q, N) ≤ q²/(2N); more precisely ≤ q(q−1)/(2N).

**Proof.** For each of the C(q, 2) = q(q−1)/2 pairs i < j, Pr[yᵢ = y_j] = 1/N. A collision means some pair collides; the union bound gives coll ≤ q(q−1)/(2N). ∎

**Theorem (lower bound).** If q ≤ √(2N), then coll(q, N) ≥ q(q−1)/(4N). In particular, q = Θ(√N) values give a collision with constant probability.

**Proof.** Let NoColl_i be the event that y₁, …, y_i are distinct. Given NoColl_i, y_{i+1} avoids the i used bins with probability 1 − i/N, so

```text
Pr[NoColl_q] = Π_{i=1}^{q−1} (1 − i/N) ≤ Π_{i=1}^{q−1} e^{−i/N} = e^{−Σ i/N} = e^{−q(q−1)/(2N)}     (using 1 − x ≤ e^{−x})
coll(q, N) = 1 − Pr[NoColl_q] ≥ 1 − e^{−q(q−1)/(2N)} ≥ q(q−1)/(4N)
```

The last step uses e^{−x} ≤ 1 − x/2 with x = q(q−1)/(2N), which is allowed because q ≤ √(2N) gives x < q²/(2N) ≤ 1. ∎

Rules of thumb: coll ≈ 1 − e^{−q²/(2N)}; probability 1/2 is reached at q ≈ √(2 ln 2 · N) ≈ 1.18·√N.

**Worked example 3.** (a) N = 365, q = 23. (b) N = 2^64 (a 64-bit hash), q = 2^32.

```text
(a) exact: 1 − Π_{i=1}^{22}(1 − i/365) = 0.5073
    upper: 23·22/(2·365) = 253/365 = 0.693        lower (23 ≤ √730 ≈ 27.0): 253/730 = 0.347
    0.347 ≤ 0.507 ≤ 0.693 ✓
(b) x = q(q−1)/(2N) ≈ 2^64/2^65 = 0.5
    upper bound 0.5;  lower bound 0.25;  approximation 1 − e^{−0.5} ≈ 0.393
```

Uses in the book: a generic collision-finding attack on an ℓ-bit hash needs only about 2^{ℓ/2} evaluations (so 256-bit outputs for 128-bit collision security, chapter 6); a uniformly chosen n-bit IV or nonce repeats after about 2^{n/2} encryptions, which drives the concrete bounds for CBC and CTR modes (chapter 3); the small-space birthday attack and the baby-step/giant-step and Pollard-rho analyses in chapter 10 rest on the same count.

```python
from math import exp, prod
def coll(q, N):
    return 1 - prod(1 - i / N for i in range(q))
print(round(coll(23, 365), 4), round(23 * 22 / 730, 4), round(23 * 22 / 1460, 4))
print(round(1 - exp(-0.5), 4))
# 0.5073 0.6932 0.3466   (exact, upper bound, lower bound)
# 0.3935
```

## A.5 Identify when division is available

Topic: **finite fields** (companion level: what the book needs for AES, Shamir sharing and elliptic curves).

A finite field has inverses for all nonzero elements, not just well-defined addition and multiplication. Modulo a prime, these operations form a field; modulo 8, the product 2·4 equals zero despite both factors being nonzero.

**Definition.** A field (F, +, ·) is a set with two operations such that (F, +) is an abelian group with identity 0, (F \ {0}, ·) is an abelian group with identity 1, and multiplication distributes over addition. Consequences: no zero divisors (ab = 0 ⇒ a = 0 or b = 0), so a nonzero polynomial of degree d has at most d roots, and linear equations ax = b (a ≠ 0) have exactly one solution. These are exactly the facts Shamir sharing (chapter 15) relies on.

**Prime fields.** ℤ_p with p prime is a field: for a ≢ 0, gcd(a, p) = 1, so the extended Euclidean algorithm gives a⁻¹ (appendix B). ℤ_m for composite m = ab (1 < a, b < m) is not: a·b ≡ 0 with a, b ≠ 0, and a has no inverse.

**Structure theorems (quoted).**

- Every finite field has p^k elements for some prime p (its *characteristic*: 1 + 1 + … + 1, p times, is 0) and some k ≥ 1; for each prime power there is exactly one field up to isomorphism, written F_{p^k} or GF(p^k).
- The multiplicative group F*_{p^k} is cyclic of order p^k − 1, and a^{p^k} = a for every a (Fermat's little theorem generalized).
- F_{p^k} can be built as polynomials over F_p of degree < k, added coefficientwise and multiplied modulo a fixed irreducible polynomial f(x) of degree k (one with no nontrivial factorization over F_p).

**Characteristic 2.** In GF(2^k), elements are k-bit strings (coefficient vectors), addition is XOR, and multiplication is polynomial multiplication followed by reduction mod f(x). Multiplying by x is a left shift, followed by XOR with f when the top bit overflows ("xtime"). AES uses GF(2⁸) with f(x) = x⁸ + x⁴ + x³ + x + 1 (bit pattern 0x11B) for its S-box inversion and MixColumns (chapter 7).

**Worked example 4 (GF(8)).** Take f(x) = x³ + x + 1 over F₂ (irreducible: it has no root in F₂, since f(0) = f(1) = 1, and a reducible cubic must have a linear factor). So x³ = x + 1 in this field.

```text
Multiply (x² + 1)(x² + x) = x⁴ + x³ + x² + x
  x³ = x + 1,  x⁴ = x·x³ = x² + x
  ⇒ (x² + x) + (x + 1) + x² + x = x + 1          (bits: 101 · 110 = 011)
Powers of x: 1, x, x², x+1, x²+x, x²+x+1, x²+1, then x⁷ = 1
  (as bits 001, 010, 100, 011, 110, 111, 101): x generates all 7 nonzero elements, so F*₈ is cyclic.
Inverse of x: x·(x² + 1) = x³ + x = (x + 1) + x = 1,  so x⁻¹ = x² + 1   (010⁻¹ = 101).
```

**Worked example 5 (GF(2⁸), AES polynomial).** Compute 0x2B · 0x0E by shift-and-XOR, writing 0x0E = 0x02 ⊕ 0x04 ⊕ 0x08:

```text
0x2B·0x02 = 0x56                      (top bit of 0x2B was 0: plain shift)
0x2B·0x04 = 0x56·0x02 = 0xAC          (top bit of 0x56 was 0)
0x2B·0x08 = 0xAC·0x02 = 0x158 ⊕ 0x11B = 0x43   (overflow: reduce)
0x2B·0x0E = 0x56 ⊕ 0xAC ⊕ 0x43 = 0xFA ⊕ 0x43 = 0xB9
```

```python
def gf_mul(a, b, mod=0x11B, deg=8):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> deg & 1:
            a ^= mod
    return r

print(hex(gf_mul(0x2B, 0x0E)), gf_mul(0b101, 0b110, 0b1011, 3), gf_mul(0b010, 0b101, 0b1011, 3))
# 0xb9 3 1
```

## Original practice check

Can an event probability upper bound be used as an exact frequency prediction? **Answer:** No. For a union, the bound can overcount overlap; compare it with a model or measurement suited to the decision.

## Common mistakes / exam traps

- **Using the union bound as an equality,** or claiming it needs independence. It needs neither; it is exact only for disjoint events.
- **Applying the birthday lower bound outside q ≤ √(2N).** The bound q(q−1)/(4N) can exceed 1 otherwise; it is the step e^{−x} ≤ 1 − x/2 that needs x ≤ 1.
- **Mixing up the upper and lower birthday bounds.** Upper (union bound): q²/(2N) — use it to show an *adversary* fails. Lower: q(q−1)/(4N) — use it to show an *attack* succeeds.
- **Measuring cost in the value instead of the length.** An algorithm running in time O(N) on input N is exponential in n = ‖N‖.
- **Thinking 1/n^{100} is negligible because it is tiny.** Negligible means smaller than every inverse polynomial eventually; 1/n^{100} is itself an inverse polynomial.
- **Forgetting "for all sufficiently large n".** A function that is small only on some n is not negligible.
- **Conditioning on a probability-zero event,** or reading Pr[A | B] as Pr[B | A] (see the Bayes example).
- **Assuming E[XY] = E[X]E[Y] without independence,** while forgetting that linearity E[X + Y] = E[X] + E[Y] needs nothing.
- **Treating ℤ_{2^8} (bytes with addition mod 256) as GF(2⁸).** The field uses XOR and polynomial multiplication mod an irreducible polynomial; ℤ_256 is not a field.
- **Calling ℤ_m a field for composite m.** Elements sharing a factor with m have no inverse.

## Cheat sheet

```text
1 − x ≤ e^{−x} (all x);   e^{−x} ≤ 1 − x/2 (0 ≤ x ≤ 1);   1 − qp ≤ (1 − p)^q
Σ_{i=1}^{n} i = n(n+1)/2;   Σ_{i<n} r^i = (r^n − 1)/(r − 1)
O: ≤ c·g eventually;  Ω: ≥;  Θ: both;  o: ratio → 0;  ω: ratio → ∞
poly: O(n^c);  negl: < 1/p(n) eventually for every poly p;  poly·negl = negl;  negl + negl = negl
Pr[A|B] = Pr[A∧B]/Pr[B];  total prob;  Bayes;  union bound;  Pr[A] ≤ Pr[A ∧ ¬Bad] + Pr[Bad]
E linear always;  Markov Pr[X ≥ a] ≤ E[X]/a;  geometric: 1/p expected trials, fail t times ≤ e^{−pt}
Birthday: q(q−1)/(4N) ≤ coll(q,N) ≤ q(q−1)/(2N)   (lower needs q ≤ √(2N));  50% at q ≈ 1.18√N
Field: + group, · group on nonzero, distributive.  ℤ_p field;  ℤ_m (m composite) not.
|F| = p^k;  F* cyclic of order p^k − 1;  GF(2^k): add = XOR, multiply mod irreducible f.
AES field: GF(2⁸), f = x⁸ + x⁴ + x³ + x + 1 (0x11B); xtime = shift, XOR 0x1B on overflow.
```

## Practice problems

**1.** Prove that for all integers q ≥ 1 and 0 ≤ p ≤ 1, 1 − e^{−qp} ≤ 1 − (1 − p)^q ≤ qp. Interpret for q independent attempts each succeeding with probability p.

**Solution.** Lower: 1 − p ≤ e^{−p}, both sides non-negative, so (1 − p)^q ≤ e^{−qp}, hence 1 − (1 − p)^q ≥ 1 − e^{−qp}. Upper: 1 − (1 − p)^q is the probability that at least one of q independent events of probability p occurs; by the union bound it is ≤ qp. Interpretation: q attempts succeed with probability at most qp (useful to show a guessing adversary fails), and at least 1 − e^{−qp} (so about 1/p attempts give constant success).

**2.** Which are negligible? (a) 2^{−n/3}; (b) n^{−20}; (c) 2^{−(log₂ n)²}; (d) 1/(n log n); (e) f(n) = 2^{−n} for n prime and 1/n otherwise.

**Solution.** (a) Yes: for any c, n^c·2^{−n/3} → 0. (b) No: it is an inverse polynomial. (c) Yes: 2^{−(log n)²} = n^{−log n}, and log n exceeds every constant c eventually. (d) No: 1/(n log n) ≥ 1/n² for n ≥ 2, so it is not below 1/n² eventually. (e) No: for infinitely many n (all composites) f(n) = 1/n, so f is not eventually below 1/n².

**3.** Show directly from the definition that the sum of two negligible functions is negligible.

**Solution.** Let f, g be negligible and p a polynomial. Apply the definition to the polynomial 2p: there are N_f, N_g with f(n) < 1/(2p(n)) for n > N_f and g(n) < 1/(2p(n)) for n > N_g. For n > max(N_f, N_g), f(n) + g(n) < 1/p(n). Since p was arbitrary, f + g is negligible.

**4.** In an indistinguishability experiment an adversary outputs 1 with probability 0.62 when b = 1 and 0.48 when b = 0. Compute Pr[b' = b].

**Solution.** Pr[b' = b] = 1/2·Pr[b' = 1 | b = 1] + 1/2·Pr[b' = 0 | b = 0] = 1/2·0.62 + 1/2·(1 − 0.48) = 0.31 + 0.26 = 0.57. Advantage over 1/2 is 0.07 = 1/2·(0.62 − 0.48).

**5.** A system assigns each message a uniformly random 96-bit nonce. Give an upper bound on the probability of any repeat among 2^{32} messages, and the number of messages at which a repeat has probability roughly 1/2.

**Solution.** Upper bound q²/(2N) = 2^{64}/2^{97} = 2^{−33} ≈ 1.2·10^{−10}. Probability 1/2 occurs around q ≈ 1.18·√(2^{96}) = 1.18·2^{48} ≈ 3.3·10^{14} messages. The lower bound confirms this is real: at q = 2^{48}, q ≤ √(2N) = 2^{48.5}, so coll ≥ q(q−1)/(4N) ≈ 2^{96}/2^{98} = 1/4.

**6.** Using only the birthday bounds, show that coll(40, 365) ≥ 0.53, and compare with the upper bound.

**Solution.** √(2·365) ≈ 27.0 < 40, so the stated lower bound q(q−1)/(4N) does not apply directly. Use the intermediate inequality instead, which holds for every q: coll ≥ 1 − e^{−q(q−1)/(2N)} = 1 − e^{−1560/730} = 1 − e^{−2.137} ≈ 1 − 0.118 = 0.882 ≥ 0.53. (The exact value is 0.891.) The upper bound q(q−1)/(2N) = 2.14 is useless here, being > 1.

**7.** A sampler draws uniform 8-bit strings until it gets a value < 200. Find the expected number of draws and the probability that 10 draws all fail.

**Solution.** Success probability p = 200/256 = 0.78125, so the expected number of draws is 1/p = 1.28. Ten failures: (56/256)^{10} = 0.21875^{10} ≈ 2.5·10^{−7}.

**8.** Show that ℤ_9 is not a field by exhibiting zero divisors, and list which elements of ℤ_9 have inverses.

**Solution.** 3·3 = 9 ≡ 0 and 3·6 = 18 ≡ 0 with 3, 6 ≠ 0, so ℤ_9 has zero divisors; 3 and 6 have no inverses. The invertible elements are those coprime to 9: 1, 2, 4, 5, 7, 8 (inverses 1, 5, 7, 2, 4, 8 respectively; e.g. 2·5 = 10 ≡ 1).

**9.** In GF(8) = F₂[x]/(x³ + x + 1), compute (x² + x + 1)·(x + 1) and the inverse of x + 1.

**Solution.** (x² + x + 1)(x + 1) = x³ + x² + x + x² + x + 1 = x³ + 1 = (x + 1) + 1 = x. For the inverse, from the list of powers x + 1 = x³, so (x + 1)⁻¹ = x^{−3} = x⁴ = x² + x. Check: (x + 1)(x² + x) = x³ + x² + x² + x = x³ + x = (x + 1) + x = 1 ✓.
