# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/floor-ceil-and-rint/problem?isFullScreen=true
# Problem     Floor, Ceil and Rint
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-21, 08:39 a.m.
# ──────────────────────────────────────────────────

import numpy

numpy.set_printoptions(legacy='1.13')

A = numpy.array(input().split(), float)

print(numpy.floor(A))
print(numpy.ceil(A))
print(numpy.rint(A))


