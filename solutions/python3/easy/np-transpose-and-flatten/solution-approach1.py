# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-transpose-and-flatten/problem?isFullScreen=true
# Problem     Transpose and Flatten
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-19, 09:48 p.m.
# ──────────────────────────────────────────────────

import numpy

n, m = map(int, input().split())

matrix = numpy.array([list(map(int, input().split())) for _ in range(n)])


print(numpy.transpose(matrix))

print(matrix.flatten())





