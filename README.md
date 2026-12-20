# Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/fynix39/even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/fynix39/even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun First-to-Pass Even-Square Sum bounty.

`main.py` (Python 3, standard library only) reads the one `.in` file from
`MAKEFUN_INPUT_DIR` (falling back to `/input`), sums the squares of the even
integers on the line — 0 and negative evens included, odd integers ignored —
using exact big-integer arithmetic, and writes the answer plus a line feed to
the matching `.out` file in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

Evenness is decided from each token's last byte (an ASCII digit's byte value
has the same parity as the digit), so odd integers — however large — never
reach `int()` at all. With no even integer on the line the answer is `0`.
