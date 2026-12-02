# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-concatenate/problem?isFullScreen=true
# Problem     Concatenate
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:36 p.m.
# ──────────────────────────────────────────────────

import numpy as np 

n,m,p = map(int,input().split())

arr1 = [list(map(int, input().split())) for _ in range(n)]

arr2 = [list(map(int, input().split())) for _ in range(m)]


arr1 = np.array(arr1)
arr2 = np.array(arr2)

print(np.concatenate((arr1, arr2), axis=0))



