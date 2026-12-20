# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-shape-reshape/problem?isFullScreen=true
# Problem     Shape and Reshape
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-20, 09:58 a.m.
# ──────────────────────────────────────────────────

import numpy

a = numpy.array(list(map(int, input().split())))

print(a.reshape(3,3))
