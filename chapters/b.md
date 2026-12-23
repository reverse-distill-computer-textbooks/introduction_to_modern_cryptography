# B · Basic Algorithmic Number Theory

[Authors’ third-edition contents](https://www.cs.umd.edu/~jkatz/imc/toc-preface-3rd.pdf)

This appendix shows that the number-theoretic operations used by every public-key scheme in the book run in time polynomial in the bit length of their inputs: arithmetic, gcd and modular inverses, modular exponentiation, Montgomery multiplication, sampling uniform group elements, and finding generators. Throughout, n or ‖a‖ denotes the bit length of an integer (‖a‖ = ⌊log₂ a⌋ + 1), and "efficient" means polynomial in these lengths, never in the values themselves.

## Learning outcomes

- State the bit complexity of addition, multiplication and division with remainder, and explain why "polynomial time" refers to bit length.
- Run the Euclidean and extended Euclidean algorithms by hand, prove the O(n) bound on the number of steps, and use them to compute modular inverses.
- Compute modular powers by square-and-multiply, count the multiplications, and explain why naive repeated multiplication is exponential.
- Carry out one Montgomery multiplication (REDC) with toy numbers and explain what it buys.
- Sample uniform elements of ℤ_N, ℤ*_N and prime-order subgroups correctly, and quantify the bias of "take it mod N".
- Test whether g generates a cyclic group of order m given the factorization of m, and explain how generators are found.

## B.1 Work with integer representations

Topic: **integer arithmetic** on multi-word integers.

An arithmetic cost claim must name the bit lengths of arguments. A giant integer comparison or product is not necessarily the same unit operation as arithmetic on a machine word.

### B.1.1 Use quotient and remainder as a contract

Topic: **basic operations and their running times**.

For positive divisor d, a remainder convention can require 0≤r<d and x=qd+r. Check languages' handling of negative operands before treating percent/remainder as mathematical modulo.

Costs for inputs of at most n bits (schoolbook algorithms, counting bit operations):

| Operation | Cost | Remark |
| --- | --- | --- |
| a + b, a − b, comparison | O(n) | one pass with carries |
| a · b | O(n²) | Karatsuba O(n^{1.585}), FFT methods faster still |
| division with remainder: a = q·b + r, 0 ≤ r < b | O(n²) | long division; gives both q and r = a mod b |

The *division theorem* says that for integers a and b > 0 there are unique q, r with a = qb + r and 0 ≤ r < b; "a mod b" means this r. Programming languages disagree on negative operands: Python's -7 % 3 is 2 (mathematical), while C's -7 % 3 is −1 (sign of the dividend). In cryptographic code the mathematical residue is what the formulas mean.

### B.1.2 Express common factors using an invariant

Topic: **the Euclidean and extended Euclidean algorithms**.

The Euclidean recurrence preserves gcd when (a,b) is replaced by (b,a mod b). For a benign example gcd(30,18)=6, and 6=2·18−30 is a Bézout identity that also witnesses the greatest common divisor.

Why the invariant holds: a mod b = a − qb, so any common divisor of a and b divides a mod b, and any common divisor of b and a mod b divides a = qb + (a mod b). The pairs (a, b) and (b, a mod b) have the same common divisors, hence the same gcd; and gcd(a, 0) = a.

```text
GCD(a, b), a ≥ b ≥ 0:
  if b = 0 return a
  return GCD(b, a mod b)

eGCD(a, b): returns (d, X, Y) with d = gcd(a, b) = X·a + Y·b
  if b = 0 return (a, 1, 0)
  q := ⌊a/b⌋, r := a mod b
  (d, X', Y') := eGCD(b, r)            # d = X'·b + Y'·r = X'·b + Y'·(a − q·b)
  return (d, Y', X' − q·Y')
```

**Running time.** Claim: every two iterations at least halve the first argument. If b ≤ a/2 then the next first argument b is already ≤ a/2. If b > a/2 then a mod b = a − b < a/2, and that value becomes the first argument two steps later. So there are at most 2‖a‖ = O(n) iterations, each a division costing O(n²): O(n³) bit operations by this crude count (a finer analysis gives O(n²)). The worst case is consecutive Fibonacci numbers (Lamé). The extended version adds only O(1) arithmetic per step, so it is also polynomial.

**Bézout's identity** (consequence): gcd(a, b) is the smallest positive integer of the form Xa + Yb. In particular gcd(a, b) = 1 iff some combination Xa + Yb equals 1.

**Worked example 1 (eGCD by table).** Keep rows (r, s, t) with r = 391·s + 299·t; each new row is old row − q·(previous row).

```text
  q |   r |  s |   t
    | 391 |  1 |   0
    | 299 |  0 |   1
  1 |  92 |  1 |  −1        391 − 1·299 = 92
  3 |  23 | −3 |   4        299 − 3·92  = 23
  4 |   0 |    |            92 = 4·23: stop
gcd(391, 299) = 23 = (−3)·391 + 4·299 = −1173 + 1196  ✓     (391 = 17·23, 299 = 13·23)
```

## B.2 Distinguish residues from representative integers

Topic: **modular arithmetic**: operations in ℤ_N with representatives in {0, …, N − 1}.

Integers differing by a multiple of m represent the same residue modulo m. Adding or multiplying residues is well-defined, but ordinary ordering of their representative integers is not a ring property.

### B.2.1 Reduce during calculations without changing the residue

Topic: **basic modular operations and their cost**.

If a≡b and c≡d modulo m, then a+c≡b+d and ac≡bd. Intermediate reduction can simplify computation, but fixed-width code must still avoid overflow before reduction.

Proof of the rule: a = b + km and c = d + lm give a + c = b + d + (k + l)m and ac = bd + (bl + dk + klm)m. Hence for n-bit N:

- [a + b mod N]: add (O(n)), subtract N if the sum is ≥ N: O(n).
- [a · b mod N]: multiply (O(n²)) then divide by N (O(n²)): O(n²). The product has up to 2n bits before reduction.
- Reducing after every step keeps all intermediates below N², which is what makes long computations (exponentiation) polynomial.

### B.2.2 Identify the prerequisite for an inverse

Topic: **computing modular inverses**.

An element has a multiplicative inverse modulo m exactly when it is coprime to m. For example, 4·3≡1 modulo 11; no multiple of 4 can be congruent to 1 modulo 8.

Proof and algorithm together: if gcd(a, N) = 1, eGCD returns X, Y with Xa + YN = 1, so Xa ≡ 1 (mod N) and a⁻¹ = X mod N. Conversely if d = gcd(a, N) > 1, every multiple ka is divisible by d, and so is every number ≡ ka (mod N); since d ∤ 1, ka ≢ 1. Cost O(n³) (crude), so inverses are efficient. (For prime N one can also use a⁻¹ = a^{N−2} mod N by Fermat.)

**Worked example 2.** Find 41⁻¹ mod 192.

```text
  q |   r |   s |    t        (r = 192·s + 41·t)
    | 192 |   1 |    0
    |  41 |   0 |    1
  4 |  28 |   1 |   −4
  1 |  13 |  −1 |    5
  2 |   2 |   3 |  −14
  6 |   1 | −19 |   89
1 = (−19)·192 + 89·41,  so 41⁻¹ ≡ 89 (mod 192).   Check: 41·89 = 3649 = 19·192 + 1  ✓
```

### B.2.3 Compute an ordinary power with bounded intermediates

Topic: **modular exponentiation (square-and-multiply)**.

In public modular arithmetic, exponent bits permit repeated squaring and accumulation. For instance, 3²≡2 modulo 7, so 3⁴≡4. This is a math example; real secret-dependent operations need reviewed libraries.

Computing a^b mod N by multiplying a by itself b − 1 times takes b ≈ 2^{‖b‖} steps: exponential in the input length. Square-and-multiply uses the binary expansion b = Σ b_i 2^i:

```text
ModExp(a, b, N), left to right, b = (b_{ℓ−1} … b₁ b₀)₂:
  x := 1
  for i = ℓ−1 down to 0:
      x := x² mod N
      if b_i = 1: x := x·a mod N
  return x
Invariant: after processing the top bits, x = a^{(bits processed so far, as a number)} mod N.
```

At most 2ℓ multiplications of n-bit numbers, so the cost is O(‖b‖·‖N‖²). The right-to-left variant keeps a running square a^{2^i} and multiplies it into the result for each 1-bit; same count. In a group of known order m one may first reduce the exponent mod m (e.g. mod φ(N) in ℤ*_N), and a negative exponent means a power of the inverse.

**Worked example 3.** 7⁴⁵ mod 101, with 45 = 101101₂.

```text
bit | square        | multiply by 7 if bit = 1
 1  | 1² = 1        | 7
 0  | 7² = 49       | –
 1  | 49² ≡ 78      | 78·7 = 546 ≡ 41
 1  | 41² ≡ 65      | 65·7 = 455 ≡ 51
 0  | 51² ≡ 76      | –
 1  | 76² ≡ 19      | 19·7 = 133 ≡ 32
7⁴⁵ mod 101 = 32  (instead of 44 multiplications, 6 squarings and 4 multiplications)
```

```python
def egcd(a, b):
    if b == 0:
        return a, 1, 0
    d, x, y = egcd(b, a % b)
    return d, y, x - (a // b) * y

def mod_exp(a, b, n):
    x = 1
    for bit in bin(b)[2:]:
        x = x * x % n
        if bit == "1":
            x = x * a % n
    return x

print(egcd(391, 299), egcd(192, 41)[2] % 192, mod_exp(7, 45, 101), pow(7, 45, 101))
# (23, -3, 4) 89 32 32
```

Note on secrets: the sequence of squarings and multiplications above depends on the exponent's bits, so timing or power measurements can reveal a secret exponent. Production libraries use constant-time ladders; this note teaches the arithmetic only.

### B.2.4 Understand an alternate residue representation

Topic: **Montgomery multiplication** (marked optional in many courses).

Montgomery arithmetic represents values with a factor chosen to make repeated modular products efficient; the representation and final conversion are part of the contract. Use vetted implementations where machine arithmetic and timing properties matter.

The cost of a·b mod N is dominated by the division by N. Montgomery's idea: pick R = 2^k > N with gcd(R, N) = 1 (N odd), so that dividing by R is a shift and reducing mod R is masking. Work with *Montgomery forms* ã = aR mod N.

```text
Precompute N' = −N⁻¹ mod R.
REDC(T), for 0 ≤ T < N·R:   returns T·R⁻¹ mod N
  m := (T mod R)·N' mod R          # chosen so that T + mN ≡ 0 (mod R)
  u := (T + m·N) / R               # exact division: a shift
  if u ≥ N: u := u − N
  return u
Montgomery product:  MonPro(ã, b̃) = REDC(ã·b̃) = (aR)(bR)R⁻¹ = (ab)R mod N  — the form of ab.
Conversions: into form ã = aR mod N (or REDC(a·(R² mod N))); out of form a = REDC(ã).
```

Why T + mN ≡ 0 (mod R): T + (T·N')N ≡ T − T·N⁻¹·N = 0. Why u < 2N: T < NR and mN < RN give T + mN < 2NR. Conversions cost a little, so Montgomery pays off for long chains such as exponentiation, where every multiplication stays in form.

**Worked example 4.** N = 97, R = 128 = 2⁷, compute 45·76 mod 97.

```text
N' = −97⁻¹ mod 128 = 95                     (97·95 = 9215 = 72·128 − 1)
ã = 45·128 mod 97 = 37,   b̃ = 76·128 mod 97 = 28
T = 37·28 = 1036;  T mod 128 = 12;  m = 12·95 mod 128 = 116
T + mN = 1036 + 11252 = 12288 = 96·128  ⇒  u = 96  (< 97, no subtraction)  = form of the product
Out of form: REDC(96): m = 96·95 mod 128 = 32;  (96 + 32·97)/128 = 3200/128 = 25
Check: 45·76 = 3420 = 35·97 + 25  ✓
```

### B.2.5 Preserve uniformity on the intended space

Topic: **choosing a uniform group element**.

Mapping uniform integers into a smaller group by taking a remainder yields bias when the domains do not fit evenly. Use a reviewed sampler for the precise domain, not a generic conversion that silently changes the distribution.

*Uniform element of ℤ_N (rejection sampling).* With n = ‖N‖: choose a uniform n-bit string x; if x < N output it, else retry. Each try succeeds with probability N/2^n > 1/2, so the expected number of tries is < 2, and t tries all fail with probability < 2^{−t}. The output is exactly uniform (conditioning a uniform value on landing in {0, …, N − 1}). Implementations cap t (say t = n) and accept a negligible failure probability.

*Why not x mod N?* If x is uniform on {0, …, 2^n − 1} and 2^n = kN + s with 0 < s < N, then residues 0, …, s − 1 occur k + 1 ways and the others k ways. Example: 8-bit x mod 200: 256 = 200 + 56, so values 0–55 have probability 2/256 and 56–199 have 1/256. Taking x with n + λ bits before reducing makes the bias at most 2^{−λ} (statistical distance), an acceptable alternative.

*Uniform element of ℤ*_N.* Rejection-sample from ℤ_N and also reject if gcd(x, N) ≠ 1. For N = pq the acceptance probability per try is φ(N)/2^n ≥ (1/2)·(1 − 1/p − 1/q), close to 1/2. (Finding x with gcd(x, N) > 1 would factor N, so in practice rejections of this kind never happen.)

*Prime-order subgroup of ℤ*_p, p = rq + 1.* x ↦ x^r mod p maps ℤ*_p onto the order-q subgroup with every fibre of size r, so raising a uniform x ∈ ℤ*_p to the r-th power gives a uniform subgroup element (reject 1 if a generator is wanted). For a safe prime p = 2q + 1 this is just squaring: the order-q subgroup is QR_p. Example p = 23: 3² = 9, 5² = 2, 10² = 8, and each satisfies y¹¹ ≡ 1.

*Uniform quadratic residue mod N:* square a uniform x ∈ ℤ*_N (each residue has the same number of roots).

## B.3 Distinguish a group from one of its subgroups

Topic: **finding a generator of a cyclic group**.

A generator covers the specified cyclic group under repeated group operations. An element can have smaller order and enumerate only a proper subgroup; naming the ambient group is essential.

### B.3.1 Reason about order on small examples

Topic: **group-theoretic background**.

In addition modulo 8, repeated addition of 2 reaches only {0,2,4,6}; its order is four. Adding 3 instead visits every residue because 3 is coprime to 8.

Facts for a finite group G of order m (written multiplicatively) and g ∈ G with order ord(g) = least i ≥ 1 with g^i = 1:

1. g^x = 1 ⇔ ord(g) | x. (Write x = q·ord(g) + r with 0 ≤ r < ord(g); then g^x = g^r, which is 1 only if r = 0.)
2. **Lagrange:** ord(g) divides m, since ⟨g⟩ is a subgroup of size ord(g). Hence g^m = 1.
3. If G is cyclic of order m with generator g, then ord(g^k) = m / gcd(k, m); so g^k is a generator iff gcd(k, m) = 1, and G has exactly φ(m) generators.
4. **Generator test.** Let m = Π p_i^{e_i}. Then h ∈ G is a generator iff h^{m/p_i} ≠ 1 for every prime p_i dividing m.
   *Proof.* If h generates, ord(h) = m does not divide m/p_i, so h^{m/p_i} ≠ 1 by fact 1. Conversely, if ord(h) = d < m, then d | m is a proper divisor, so d | m/p_i for some prime p_i | m, giving h^{m/p_i} = 1.

The additive example fits: in (ℤ_8, +), the order of 2 is 8/gcd(2, 8) = 4 and the order of 3 is 8/gcd(3, 8) = 8.

### B.3.2 Use order information to validate design assumptions

Topic: **efficient algorithms for finding a generator**.

Known group structure can support efficient generator certification in an appropriate public model. A few distinct observed values do not establish full group coverage; for deployment use proven groups and approved parameters.

```text
FindGenerator(G, m, prime factors p₁, …, p_k of m):
  repeat:
      h ← G uniform
      if h^{m/p_i} ≠ 1 for all i: return h
```

Each test costs k exponentiations (k ≤ log₂ m), and a uniform h is a generator with probability φ(m)/m. A standard number-theory bound gives φ(m)/m = Ω(1/log log m), so the expected number of tries is polynomial. The catch is that the factorization of m must be known: for ℤ*_p with m = p − 1, one therefore generates p together with the factorization of p − 1, e.g. a safe prime p = 2q + 1 (factors 2 and q). Then h is a generator of ℤ*_p iff h² ≠ 1 and h^q ≠ 1, and φ(p − 1)/(p − 1) = (q − 1)/(2q) ≈ 1/2. In a group of prime order q, every element except 1 is a generator, which is one reason cryptography prefers prime-order groups.

**Worked example 5.** (a) p = 23 = 2·11 + 1. (b) p = 31, with 30 = 2·3·5.

```text
(a) g = 2: 2² = 4 ≠ 1 but 2¹¹ ≡ 1  ⇒ order divides 11: not a generator (it generates the QR subgroup)
    g = 5: 5² ≡ 2 ≠ 1 and 5¹¹ ≡ 22 ≡ −1 ≠ 1  ⇒ generator of ℤ*_23
(b) test exponents 30/2 = 15, 30/3 = 10, 30/5 = 6
    g = 2: 2¹⁵ ≡ 1  ⇒ not a generator (indeed 2⁵ = 32 ≡ 1)
    g = 3: 3¹⁵ ≡ 30, 3¹⁰ ≡ 25, 3⁶ ≡ 16, none equal 1  ⇒ generator
    Among 1..30 there are φ(30) = 8 generators: probability 8/30 ≈ 0.27 per random try.
```

## Original practice check

A service treats x/a as multiplying by a modular inverse. Is that always defined modulo 12? **Answer:** No. It is defined only if gcd(a,12)=1. A shared factor makes an inverse impossible.

## Common mistakes / exam traps

- **Calling an algorithm polynomial because it is polynomial in the value.** Trial division and naive exponentiation are exponential in the bit length.
- **Forgetting to reduce intermediates.** Computing a^b in full and reducing at the end produces numbers with about b·‖a‖ bits: exponential size.
- **Sign errors in eGCD.** Always verify X·a + Y·b = d at the end, and reduce a negative X mod N before reporting an inverse.
- **Asking for an inverse that does not exist.** a⁻¹ mod N exists iff gcd(a, N) = 1; eGCD tells you which case you are in.
- **Using % on negative numbers as if it were mathematical mod** (C, Java, Rust's % keep the dividend's sign).
- **Sampling with x mod N and calling it uniform.** It is biased unless N divides 2^n; use rejection sampling or extra bits.
- **Testing a generator by checking only h^{(p−1)/2}.** You need h^{m/p_i} ≠ 1 for *every* prime factor p_i of m (for a safe prime, both 2 and q).
- **Thinking any element of ℤ*_p generates.** Only φ(p − 1) of the p − 1 elements do; in a prime-order group, all non-identity elements do.
- **Montgomery: forgetting the conversions** or picking R not coprime to N (N must be odd when R is a power of 2).

## Cheat sheet

```text
Bit costs (n-bit inputs): add O(n); multiply O(n²); divide-with-remainder O(n²)
GCD(a, b) = GCD(b, a mod b); ≤ 2‖a‖ iterations; eGCD gives X·a + Y·b = gcd(a, b)
a⁻¹ mod N exists ⇔ gcd(a, N) = 1; a⁻¹ = X mod N from eGCD; cost O(n³) crude
[a ± b], [a·b] mod N: O(n), O(n²); reduce after every step
Square-and-multiply: ≤ 2‖b‖ multiplications; cost O(‖b‖·‖N‖²)
Montgomery: R = 2^k > N, N odd; N' = −N⁻¹ mod R; REDC(T) = (T + ((T mod R)N' mod R)·N)/R, minus N if ≥ N
  REDC(ã·b̃) = form of ab;  in: aR mod N;  out: REDC(ã)
Uniform ℤ_N: rejection on n-bit strings, expected < 2 tries;  x mod N is biased unless N | 2^n
Uniform ℤ*_N: also reject gcd ≠ 1;  subgroup of order q in ℤ*_p (p = rq+1): x^r;  QR_N: x²
ord(g) | |G|;  g^x = 1 ⇔ ord(g) | x;  ord(g^k) = m/gcd(k, m);  φ(m) generators
Generator test: h^{m/p_i} ≠ 1 for all primes p_i | m;  safe prime p = 2q+1: h² ≠ 1 and h^q ≠ 1
```

## Practice problems

**1.** Use the extended Euclidean algorithm to find gcd(252, 198) and integers X, Y with X·252 + Y·198 = gcd.

**Solution.** 252 = 1·198 + 54; 198 = 3·54 + 36; 54 = 1·36 + 18; 36 = 2·18 + 0, so gcd = 18. Back-substitute: 18 = 54 − 36 = 54 − (198 − 3·54) = 4·54 − 198 = 4·(252 − 198) − 198 = 4·252 − 5·198. Check: 1008 − 990 = 18 ✓. So X = 4, Y = −5.

**2.** Compute 17⁻¹ mod 60, and explain why 18⁻¹ mod 60 does not exist.

**Solution.** 60 = 3·17 + 9; 17 = 1·9 + 8; 9 = 1·8 + 1. Back-substitute: 1 = 9 − 8 = 9 − (17 − 9) = 2·9 − 17 = 2·(60 − 3·17) − 17 = 2·60 − 7·17. So 17⁻¹ ≡ −7 ≡ 53 (mod 60); check 17·53 = 901 = 15·60 + 1 ✓. For 18, gcd(18, 60) = 6 > 1, so every multiple of 18 is divisible by 6 modulo 60 and none is ≡ 1.

**3.** Compute 3¹⁰⁰ mod 13 by square-and-multiply, and check the answer with Fermat's little theorem.

**Solution.** 100 = 1100100₂. Left to right: bit 1: x = 3; bit 1: 3² = 9, ·3 = 27 ≡ 1; bit 0: 1; bit 0: 1; bit 1: 1, ·3 = 3; bit 0: 3² = 9; bit 0: 9² = 81 ≡ 3. Result 3. Check: 3³ = 27 ≡ 1 (mod 13), so 3⁹⁹ = (3³)³³ ≡ 1 and 3¹⁰⁰ ≡ 3 ✓. (Fermat gives 3¹² ≡ 1, and 100 mod 12 = 4, 3⁴ = 81 ≡ 3 ✓.)

**4.** How many modular multiplications does left-to-right square-and-multiply use for exponents b = 2^k and b = 2^k − 1 (k ≥ 1)? What is the worst case for an ℓ-bit exponent?

**Solution.** b = 2^k has k + 1 bits, a single 1 on top: k + 1 squarings (the first, of x = 1, is trivial) and 1 multiplication; effectively k squarings. b = 2^k − 1 has k one-bits: k squarings and k multiplications, i.e. 2k (minus the trivial first squaring). Worst case for ℓ bits: all ones, about 2ℓ multiplications, so O(ℓ) multiplications of ‖N‖-bit numbers.

**5.** Prove that the Euclidean algorithm on inputs a ≥ b > 0 makes at most 2‖a‖ recursive calls.

**Solution.** Show that every two steps the first argument at least halves. From (a, b) the next pair is (b, a mod b) and the one after has first argument a mod b. If b ≤ a/2, then the first argument after one step is b ≤ a/2. If b > a/2, then a mod b = a − b < a/2, the first argument after two steps. Either way, after two steps the first argument is at most half. Starting from a < 2^{‖a‖}, after 2‖a‖ steps the first argument would be below 1, so the recursion has reached b = 0 by then.

**6.** An implementation samples from ℤ_192 by taking a uniform byte x and outputting x mod 192. Give the output distribution and its statistical distance from uniform.

**Solution.** 256 = 192 + 64: outputs 0–63 arise from x and x + 192 (probability 2/256 = 1/128); outputs 64–191 arise once (1/256). Statistical distance = 1/2·Σ|Pr[y] − 1/192| = 1/2·(64·(1/128 − 1/192) + 128·(1/192 − 1/256)) = 1/2·(64/384 + 128/768) = 1/2·(1/6 + 1/6) = 1/6. Rejection sampling (retry if x ≥ 192, expected 256/192 ≈ 1.33 tries) gives exactly uniform output.

**7.** p = 47 = 2·23 + 1 is a safe prime. Test g = 2, 3 and 5 as generators of ℤ*_47.

**Solution.** The test is g² ≠ 1 and g²³ ≠ 1. Computation gives 2²³ ≡ 1 and 3²³ ≡ 1 (mod 47), so 2 and 3 have order 23 (they are quadratic residues) and are not generators. 5² = 25 ≠ 1 and 5²³ ≡ 46 ≡ −1 ≠ 1, so 5 is a generator. Probability a random element generates: φ(46)/46 = 22/46 ≈ 0.48.

**8.** In Montgomery arithmetic with N = 97 and R = 128, explain why R must be coprime to N, and verify that REDC(28) returns 76 (recall 28 is the Montgomery form of 76).

**Solution.** REDC computes T·R⁻¹ mod N, which needs R invertible mod N; it also needs N' = −N⁻¹ mod R, i.e. N invertible mod R. Both mean gcd(R, N) = 1 (N odd for R a power of 2). REDC(28): m = (28 mod 128)·95 mod 128 = 2660 mod 128 = 2660 − 2560 = 100; T + mN = 28 + 9700 = 9728 = 76·128; u = 76 < 97. So REDC(28) = 76 ✓.

**9.** Let N = pq be an n-bit modulus with p, q > 2^{n/2 − 1}. Show that rejection sampling for ℤ*_N (uniform n-bit string, accept iff < N and coprime to N) needs fewer than 3 tries in expectation for large n.

**Solution.** Acceptance probability = φ(N)/2^n = (N/2^n)·(1 − 1/p)(1 − 1/q). N ≥ 2^{n−1} gives N/2^n ≥ 1/2, and (1 − 1/p)(1 − 1/q) ≥ 1 − 1/p − 1/q ≥ 1 − 2^{2 − n/2} → 1. So the acceptance probability exceeds 1/2·(1 − 2^{2−n/2}) > 1/3 once n ≥ 8, and the expected number of tries (1 / acceptance) is < 3.
