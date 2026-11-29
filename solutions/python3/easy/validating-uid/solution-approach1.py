# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/validating-uid/problem?isFullScreen=true
# Problem     Validating UID 
# Difficulty  Easy
# Subdomain   Regex and Parsing
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-11-29, 09:42 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT



import re 

test_cases = int(input())

for _ in range(test_cases):
    uid = input().strip()
    
    
    valid = (
        len(uid) == 10
        and uid.isalnum
        and len(set(uid)) == 10
        and len(re.findall(r"[A-Z]", uid)) >= 2
        and len(re.findall(r"[0-9]",uid)) >= 3
        
    )
    print("Valid" if valid else "Invalid")
    
    
    
