# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-concatenate/problem?isFullScreen=true
# Problem     Concatenate
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:36 p.m.
# Technique   numpy-array-concatenation
# Time        O(N*P + M*P)
# Space       O(N*P + M*P)
# Insight     The solution reads two separate matrices into lists, converts them to NumPy arrays, and joins them along the row axis using the concatenate function.
# Interview   Before: "How would you merge two matrices of different row counts but identical column counts?" After: "I would use numpy.concatenate with axis=0, which runs in O(N*P + M*P) time to copy the elements into a new array of size (N+M)xP."
# Pitfalls    (1) Failing to ensure the column dimension P matches between both arrays, which causes a ValueError in numpy.concatenate.  (2) Assuming the default axis=0 is always appropriate when the problem might require concatenation along columns (axis=1).  (3) Neglecting to convert input lists to numpy arrays before calling the concatenation function.
# ──────────────────────────────────────────────────

import numpy as np 

n,m,p = map(int,input().split())

arr1 = [list(map(int, input().split())) for _ in range(n)]

arr2 = [list(map(int, input().split())) for _ in range(m)]


arr1 = np.array(arr1)
arr2 = np.array(arr2)

print(np.concatenate((arr1, arr2), axis=0))



