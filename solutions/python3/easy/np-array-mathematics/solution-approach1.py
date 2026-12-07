# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-array-mathematics/problem?isFullScreen=true
# Problem     Array Mathematics
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 09:07 p.m.
# ──────────────────────────────────────────────────

import numpy as np

rows, cols = map(int, input().split())


a = np.array([list(map(int, input().split())) for _ in range(rows)])

b = np.array([list(map(int, input().split())) for _ in range(rows)])






print(a + b)
print(a - b)
print(a * b)
print(np.floor_divide(a,b))
print(a % b)
print(a ** b)

