# A density bound for the powerset partition game

## Problem Statement

Partition the nonempty subsets of an $n$-element set into $m$ nonempty blocks. A first point is chosen freely. A block is active when one of its members meets the chosen set. Each subsequent point must belong to a member of an active block that is disjoint from all previously chosen points. Wiesner asks whether some terminal play activates at least $\lceil m/2\rceil$ blocks. [MathOverflow 455120](https://mathoverflow.net/questions/455120)

## Main Result

For $n\ge4$, the target is reachable whenever $m\ge 2^e-2$, where $e=\lceil(n-3)/2+\sqrt{(n-1)\log(n)/2}\rceil$. An integer criterion often improves this bound. For instance, when $n=32$ it suffices that $m\ge 2^{19}-2$, compared with the earlier bound $2^{28}-2$. For all $n\ge10$, $m\ge 2^{n-5}-2$ also suffices. The $n=8$ cases $9\le m\le13$ remain open in this work. [Earlier finite-range result](https://github.com/Thaumy810975/powerset-partition-game-seven)

## How to Verify

Run `python3 verify.py` with Python 3.10 or later. The program prints eight exact threshold rows and ends with `PASS: exact finite thresholds and counting identities`. The analytic argument, including the steps that extend beyond those rows, is in the [English PDF](proof.pdf) and the [LaTeX source](proof.tex). A [Chinese proof](中文证明.md) is included.

## Proof Overview

Fix a starting point and count the members of active blocks that can serve as witnesses for moves. If their traces shatter a set of points, those points can be chosen in succession, leaving one witness for a final move. Sauer–Shelah bounds the number of witnesses when a long play is absent. A binomial tail estimate then forces either a long play or sufficiently many blocks that two moves already suffice. An exact iteration also counts the members at distance one from their block union.

## AI Assistance Disclosure

Zhang Weizhi (Capital Medical University) directed the investigation. OpenAI Codex developed the proof and verification code and drafted the notes. The code independently recomputes the finite bounds in the paper. Independent human review has not been recorded.

The code is available under the [MIT license](LICENSE). The notes and PDF are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
