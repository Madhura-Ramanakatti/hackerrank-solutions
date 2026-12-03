# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/re-findall-re-finditer/problem?isFullScreen=true
# Problem     Re.findall() & Re.finditer()
# Difficulty  Easy
# Subdomain   Regex and Parsing
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:21 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT\\


import re

s = input().strip()
matches = re.findall(r'(?<=[b-df-hj-np-tv-zB-DF-HJ-NP-TV-Z])[aeiouAEIOU]{2,}(?=[b-df-hj-np-tv-zB-DF-HJ-NP-TV-Z])', s)

print(*matches, sep='\n') if matches else print(-1)
