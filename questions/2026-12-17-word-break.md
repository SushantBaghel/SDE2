---
date: 2026-12-17
topic: dsa
pattern: dynamic-programming (1D)
companies: Amazon, Google, Microsoft, Adobe
status: open
next_review: 2026-12-20
solution: ../solutions/WordBreak.java
---

## Question
Given a string `s` and a dictionary `wordDict`, return `true` if `s` can
be segmented into a space-separated sequence of one or more dictionary
words. Words may be reused any number of times.
Example: `s = "leetcode"`, `wordDict = ["leet", "code"]` → `true`.

## Brute force
Recursively try every prefix of the remaining string: for each cut
point, check if the prefix is in the dictionary, and if so, recurse on
the rest. Without memoization, overlapping subproblems (the same
remaining suffix gets re-solved many times) blow this up.
- **Time:** O(2ⁿ) worst case · **Space:** O(n) recursion depth

```java
// brute force (exponential, no memo)
boolean wordBreak(String s, Set<String> dict) {
    if (s.isEmpty()) return true;
    for (int end = 1; end <= s.length(); end++) {
        if (dict.contains(s.substring(0, end))
            && wordBreak(s.substring(end), dict)) return true;
    }
    return false;
}
```

## Optimized
**1D DP (bottom-up).** `dp[i]` = true if `s[0..i)` can be segmented.
`dp[0] = true` (empty prefix). For each `i`, check every `j < i`:
if `dp[j]` is true and `s.substring(j, i)` is a dictionary word, then
`dp[i] = true`.
- **Time:** O(n² ) for the double loop, × O(1) average for a `HashSet`
  substring lookup (string hashing/slicing itself is O(n), so strictly
  O(n³) if you count substring creation cost — mention this nuance)
- **Space:** O(n) for the `dp` array (+ O(dict size) for the set)

```java
public boolean wordBreak(String s, List<String> wordDict) {
    Set<String> dict = new HashSet<>(wordDict);
    boolean[] dp = new boolean[s.length() + 1];
    dp[0] = true;
    for (int i = 1; i <= s.length(); i++) {
        for (int j = 0; j < i; j++) {
            if (dp[j] && dict.contains(s.substring(j, i))) {
                dp[i] = true;
                break;
            }
        }
    }
    return dp[s.length()];
}
```

This is the same recursion as the brute force, just computed
bottom-up so each `dp[i]` is solved once instead of exponentially many
times — the memoized top-down version would hit identical complexity.

## Pattern / technique
**Linear DP where `dp[i]` depends on "is there some earlier true `dp[j]`
plus a valid piece from j to i"** — the same shape as "palindrome
partitioning" (min cuts) and "decode ways". Recognize it whenever the
problem is "can you partition/segment this sequence such that every
piece satisfies some condition".

## Notes for next review
Be ready to also return **all** possible segmentations (Word Break II)
— that's the same DP used as a feasibility pruning step before a
backtracking/DFS that actually builds the sentences.
