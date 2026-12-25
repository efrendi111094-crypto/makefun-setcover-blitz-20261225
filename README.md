# Set Cover Blitz: exact minimum cover for 64 instances, U up to 40, M up to 64

![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)
![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/efrendi111094-crypto/makefun-setcover-blitz-20261225/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/efrendi111094-crypto/makefun-setcover-blitz-20261225/reward.svg)

Python 3.13, standard library only. Exact minimum set cover by
iterative-deepening branch and bound over bitmasks: dominated subsets
removed, elements renumbered hardest-first, packing lower bound,
greedy upper bound, failed-state memo across budgets. Reads the batch
from the one file in /input and writes one answer per instance
(minimum subsets, or -1 when impossible) to /output.

Join make.fun: https://make.fun/r/tzrh51cg
