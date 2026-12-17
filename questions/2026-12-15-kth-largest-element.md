---
date: 2026-12-15
topic: dsa
pattern: heap / quickselect
companies: Facebook/Meta, Amazon, Flipkart, Oracle
status: open
next_review: 2026-12-18
solution: ../solutions/KthLargestElement.java
---

## Question
Find the **k-th largest element** in an unsorted array (not the k-th
distinct — duplicates count by position in sorted order).
Example: `[3,2,1,5,6,4]`, k=2 → `5`.

## Brute force
Sort the array descending, return index `k-1`.
- **Time:** O(n log n) · **Space:** O(1) extra (or O(n) depending on sort)

## Optimized (two good options)

**Option A — Min-heap of size k.**
Push elements one by one; whenever heap size exceeds k, pop the smallest.
At the end, the heap's top is the k-th largest.
- **Time:** O(n log k) · **Space:** O(k)

```java
public int findKthLargest(int[] nums, int k) {
    PriorityQueue<Integer> minHeap = new PriorityQueue<>();
    for (int n : nums) {
        minHeap.offer(n);
        if (minHeap.size() > k) minHeap.poll();
    }
    return minHeap.peek();
}
```

**Option B — Quickselect** (better average case, in-place).
Like quicksort's partition, but only recurse into the side that
contains the target index (`n - k` for k-th largest in ascending order).
- **Time:** O(n) average, O(n²) worst case (bad pivot choices) ·
  **Space:** O(1) extra (in-place)

```java
public int findKthLargest(int[] nums, int k) {
    int target = nums.length - k; // index in ascending-sorted order
    int lo = 0, hi = nums.length - 1;
    while (true) {
        int p = partition(nums, lo, hi);
        if (p == target) return nums[p];
        else if (p < target) lo = p + 1;
        else hi = p - 1;
    }
}
private int partition(int[] nums, int lo, int hi) {
    int pivot = nums[hi], i = lo;
    for (int j = lo; j < hi; j++) {
        if (nums[j] < pivot) { swap(nums, i, j); i++; }
    }
    swap(nums, i, hi);
    return i;
}
```

## Pattern / technique
**"Top-k" problems → min-heap of size k** (when you need it repeatedly
or streaming), or **quickselect** (when you need just one pass, one
answer, in-place, average O(n)). Know both — interviewers often ask
"can you do better than O(n log k)?" expecting quickselect.

## Notes for next review
Mention the worst-case O(n²) of quickselect and how randomizing the
pivot (`nums[random(lo, hi)]`) fixes it in expectation — a common
follow-up question.
