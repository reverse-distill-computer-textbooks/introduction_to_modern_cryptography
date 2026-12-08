# Introduction to Modern Cryptography

Independent study notes for Jonathan Katz and Yehuda Lindell, *Introduction to Modern Cryptography*, original third edition (Chapman & Hall/CRC; released December 2020). This is not the later revised third edition. See the authors’ [edition page](https://www.cs.umd.edu/~jkatz/imc.html) and [numbered contents](https://www.cs.umd.edu/~jkatz/imc/toc-preface-3rd.pdf). Subsection labels are paraphrased. Notes emphasize mathematical definitions, honest-party functionality and defensive design, not operational cryptanalysis.

## Read

Run `python3 -m http.server 8000` from the repository root, then open [the local reader](http://localhost:8000) for the chapter index, section links, full-text search and syntax-highlighted examples. The reader uses pinned CDN scripts; the Markdown files and source can also be opened directly.

## Run the paired lab

The [finite perfect-secrecy lab](chapters/02.md) checks all 87,380 message/pad pairs for bit widths 1 through 8. It tests exact ciphertext histograms and honest-party round trips. This is a counting model, not production cryptography or a key-generation tool.

```sh
python3 examples/finite_pad.py
rustc --edition=2021 -D warnings examples/finite_pad.rs -o /tmp/finite-pad
/tmp/finite-pad
```

## Chapter index

### Part I · Introduction and Classical Cryptography

- [01 · Introduction](chapters/01.md)
- [02 · Perfectly Secret Encryption](chapters/02.md)

### Part II · Private-Key (Symmetric) Cryptography

- [03 · Private-Key Encryption](chapters/03.md)
- [04 · Message Authentication Codes](chapters/04.md)
- [05 · CCA-Security and Authenticated Encryption](chapters/05.md)
- [06 · Hash Functions and Applications](chapters/06.md)
- [07 · Practical Constructions of Symmetric-Key Primitives](chapters/07.md)
- [08 · Theoretical Constructions of Symmetric-Key Primitives](chapters/08.md)

### Part III · Public-Key (Asymmetric) Cryptography

- [09 · Number Theory and Cryptographic Hardness Assumptions](chapters/09.md)
- [10 · Algorithms for Factoring and Computing Discrete Logarithms](chapters/10.md)
- [11 · Key Management and the Public-Key Revolution](chapters/11.md)
- [12 · Public-Key Encryption](chapters/12.md)
- [13 · Digital Signature Schemes](chapters/13.md)
- [14 · Post-Quantum Cryptography](chapters/14.md)
- [15 · Advanced Topics in Public-Key Encryption](chapters/15.md)

### Appendices

- [A · Mathematical Background](chapters/a.md)
- [B · Basic Algorithmic Number Theory](chapters/b.md)

The [MIT license](LICENSE) covers only original material in this repository. The printed text, exercises and illustrations are not reproduced.
