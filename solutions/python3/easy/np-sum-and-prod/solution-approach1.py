# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-sum-and-prod/problem?isFullScreen=true
# Problem     Sum and Prod
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 08:45 a.m.
# ──────────────────────────────────────────────────

import numpy

n, m = map(int, input().split())

array = numpy.array([list(map(int, input().split())) for _ in range(n)])

print(numpy.prod(numpy.sum(array, axis = 0)))



