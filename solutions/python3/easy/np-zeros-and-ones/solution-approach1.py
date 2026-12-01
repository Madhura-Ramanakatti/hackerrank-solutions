# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-zeros-and-ones/problem?isFullScreen=true
# Problem     Zeros and Ones
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-01, 09:59 a.m.
# ──────────────────────────────────────────────────

import numpy as np

shape = tuple(map(int, input().split()))

print(np.zeros(shape, dtype=int))
print(np.ones(shape, dtype=int))


