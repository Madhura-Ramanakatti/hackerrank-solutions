# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-dot-and-cross/problem?isFullScreen=true
# Problem     Dot and Cross
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-22, 10:24 p.m.
# ──────────────────────────────────────────────────

import numpy as np

n = int(input())

A = np.array([list(map(int, input().split())) for _ in range(n)])
B = np.array([list(map(int, input().split())) for _ in range(n)])

print(np.dot(A, B))

