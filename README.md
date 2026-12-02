# Right-to-left look-and-say: a finite growth certificate

**Author: Arvind Saraswat**

**Status: AI-assisted preprint; not peer reviewed. No independent human mathematical review has been completed. Novelty of the growth-rate result remains unconfirmed.**

This project studies the length growth of the known right-to-left look-and-say sequence [OEIS A006711](https://oeis.org/A006711). The sequence itself is not new. Corrections, independent verification, and references to earlier growth-rate results are welcome.

## The sequence

Start with `1`. At each step, scan maximal runs of identical digits from right to left, appending each run's **count followed by its digit**:

```text
1 → 11 → 21 → 1112 → 1231 → 11131211 → 2112111331 → …
```

For example, reading `1112` from the right gives one `2`, then three `1`s, producing `12` + `31` = `1231`.

Equivalently, reverse the input string and apply ordinary look-and-say. This differs from reversing the output of ordinary look-and-say (OEIS A022481). For seed `1`, corresponding terms of the two variants are reversals and have equal lengths. The length sequence is [OEIS A022476](https://oeis.org/A022476).

## Result presented in the preprint

For this particular seed, let L_n be the length of the nth term. The manuscript presents a finite computational certificate and a Perron–Frobenius argument establishing

$$L_n \sim C\lambda^n,\qquad \frac{L_{n+1}}{L_n}\longrightarrow\lambda,\qquad C>0,$$

where

$$\lambda\approx1.32694887669703582414.$$

The certificate uses 158 digit blocks and 306 admissible adjacent-block pairs. Its dominant matrix component has 132 vertices and is primitive. Exact integer inequalities establish `1.3 < lambda < 1.4`.

The argument makes lambda an irrational algebraic integer of degree **at most 64**. Neither a minimal polynomial nor irreducibility of the degree-64 polynomial is established. The decimal approximation is illustrative and is not used as proof.

Read the [preprint](paper/Right_to_Left_Look_and_Say_Preprint.pdf) for the definitions, proof, polynomial coefficients, references, and limitations.

## Repository contents

Use the following layout when uploading the supplied publication files:

| Path | Contents |
| --- | --- |
| `README.md` | This project overview |
| `paper/Right_to_Left_Look_and_Say_Preprint.pdf` | Preprint dated November 19, 2026 |
| `paper/main.tex` | LaTeX manuscript source |
| `paper/hashes.tex` | Certificate identification included by the manuscript |
| `anc/certificate.json` | Block strings, replacement rules, and initial decomposition |
| `anc/verify.py` | Main exact verifier |
| `anc/audit.py` | Second verification implementation |
| `anc/README.md` | Additional computational notes |

The existing publication ZIP contains the computational files under `source/anc/`. Copy that folder to the repository root as `anc/`; place the PDF and the two LaTeX files under `paper/`.

## Reproduce the checks

Install Python 3. Both scripts use only the Python standard library; no third-party packages are required. From the repository root, run:

```bash
cd anc
python3 verify.py
python3 audit.py
```

On Windows, use `py -3` in place of `python3` if needed. Keep both scripts and `certificate.json` in the same folder. **Do not use Python's `-O` or `-OO` options:** the main verifier relies on assertions.

The main verifier checks the initial decomposition at term 26, all block-image identities, finite adjacency closure, matrix component structure, primitivity, exact spectral bounds, characteristic-polynomial coefficients, and the stated factorization. It also compares matrix-derived lengths with directly generated terms 26–40.

The second implementation uses a different run scanner and graph computations, proves positivity of the 64th power of the dominant matrix, evaluates the supplied polynomial at that matrix, and compares complete ordered strings for terms 26–34. It does **not** independently compute the characteristic polynomial.

Passing these checks verifies the specified certificate. The mathematical argument and verifier implementations remain open to independent scrutiny; this is not a proof-assistant formalization.

## Scope and open questions

- The result concerns the seed `1`; universality over other seeds is not asserted.
- The block catalogue is not claimed to be minimal.
- The exact algebraic degree of lambda remains unresolved in this manuscript.
- A comprehensive determination of prior publication of the growth theorem remains pending. No priority claim is made.
- The work has not yet been posted to arXiv and has no arXiv identifier.

## AI assistance and acknowledgements

OpenAI ChatGPT was used extensively for exploration, construction of the block catalogue, implementation of verification scripts, and preparation of the exposition. Both verification implementations came from the same AI-assisted workflow and do not constitute independent human review. Arvind Saraswat is the author; an AI system is not listed as an author.

The manuscript thanks Akhlesh Lakhtakia for supplying a scan of his 1993 paper with Clifford A. Pickover. This acknowledgement does not imply review or endorsement of the present work.

## Feedback

Please open a GitHub issue with corrections, reproducible failures, or relevant prior references. For a mathematical concern, identify the proposition or argument involved; for a computational concern, include the command, Python version, and error output.

## License

No project license has been selected or granted in this README. A public repository alone does not grant a general reuse license. Any later license choice should be recorded explicitly, with its scope distinguishing manuscript and code.
