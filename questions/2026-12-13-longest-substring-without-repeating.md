---
date: 2026-12-13
topic: dsa
pattern: sliding-window
companies: Amazon, Microsoft, Bloomberg, Adobe, Meta
status: open
next_review: 2026-12-16
solution: ../solutions/LongestSubstringWithoutRepeating.java
---

## Question
Given a string `s`, find the length of the **longest substring without
repeating characters**.
Example: `"abcabcbb"` → `3` (`"abc"`).

## Brute force
For every starting index `i`, extend `j` forward until a repeat is found,
tracking the max window seen, using a `Set` to check membership.
- **Time:** O(n²) (or O(n³) if you re-check the whole substring each time)
- **Space:** O(min(n, charset))

## Optimized
**Sliding window** with a `HashMap<Character, Integer>` storing each
character's last seen index.
- Expand the window with pointer `right`.
- If `s.charAt(right)` was seen *inside* the current window, jump
  `left` to `lastSeenIndex + 1` instead of shrinking one step at a time.
- Track `maxLen = max(maxLen, right - left + 1)` every step.
- **Time:** O(n) — each pointer moves forward at most n times.
- **Space:** O(min(n, charset))

```java
public int lengthOfLongestSubstring(String s) {
    Map<Character, Integer> lastSeen = new HashMap<>();
    int left = 0, maxLen = 0;
    for (int right = 0; right < s.length(); right++) {
        char c = s.charAt(right);
        if (lastSeen.containsKey(c) && lastSeen.get(c) >= left) {
            left = lastSeen.get(c) + 1;
        }
        lastSeen.put(c, right);
        maxLen = Math.max(maxLen, right - left + 1);
    }
    return maxLen;
}
```

## Pattern / technique
**Variable-size sliding window with a "last seen index" map.** The key
insight that separates this from the brute force: you never need to
shrink the window one character at a time — jump `left` directly past
the offending duplicate. This same shape (window + map of last-seen /
counts) solves "longest substring with at most K distinct chars",
"minimum window substring", etc.

## Notes for next review
Watch the `lastSeen.get(c) >= left` check — without the `>= left` guard
you can incorrectly move `left` backwards if the duplicate's last
occurrence was *before* the current window started.
