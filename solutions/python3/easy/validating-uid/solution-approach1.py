# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/validating-uid/problem?isFullScreen=true
# Problem     Validating UID 
# Difficulty  Easy
# Subdomain   Regex and Parsing
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-11-29, 09:43 a.m.
# Technique   regex-and-set-validation
# Time        O(N * L) where N is test cases and L is…
# Space       O(L) for set and regex storage
# Insight     The implementation validates the UID by checking length, character uniqueness via set cardinality, and frequency constraints for uppercase letters and digits using regular expressions.
# Interview   Before: I would iterate through the string and count characters manually. After: I can use regex and set properties to validate the 10-character length, uniqueness, and character type counts in O(L) time, ensuring all constraints are met efficiently.
# Pitfalls    (1) The code uses uid.isalnum as a method reference rather than calling it, which will always evaluate to True in a boolean context.  (2) Failing to account for the exact 10-character length requirement will lead to incorrect validation of strings with repeating characters.  (3) Using re.findall without considering the total length constraint might allow invalid characters if the alphanumeric check is bypassed.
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
    
    
    
