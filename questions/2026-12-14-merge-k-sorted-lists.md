---
date: 2026-12-14
topic: dsa
pattern: heap / divide-and-conquer / linked-list
companies: Google, Amazon, Microsoft, Flipkart, Walmart
status: open
next_review: 2026-12-17
solution: ../solutions/MergeKSortedLists.java
---

## Question
You're given `k` linked lists, each sorted in ascending order. Merge them
into one sorted linked list and return it.

## Brute force
Dump every node's value into an `ArrayList`, sort it, then rebuild a
linked list from the sorted values.
- **Time:** O(N log N) where N = total nodes (dominated by the sort)
- **Space:** O(N) for the array + new list

A slightly-better-but-still-brute approach: merge list 1 with list 2
(standard 2-list merge), then merge the result with list 3, then list 4...
- **Time:** O(N·k) — each of the k merges touches up to N nodes
- **Space:** O(1) extra (besides output)

## Optimized
**Min-heap (priority queue) of size k.** Push the head node of every
list into a `PriorityQueue<ListNode>` ordered by value. Repeatedly pop
the smallest, append it to the result, and push its `.next` (if any).
- **Time:** O(N log k) — N pops/pushes, each O(log k)
- **Space:** O(k) for the heap

```java
public ListNode mergeKLists(ListNode[] lists) {
    PriorityQueue<ListNode> pq = new PriorityQueue<>((a, b) -> a.val - b.val);
    for (ListNode node : lists) if (node != null) pq.offer(node);

    ListNode dummy = new ListNode(0), curr = dummy;
    while (!pq.isEmpty()) {
        ListNode smallest = pq.poll();
        curr.next = smallest;
        curr = curr.next;
        if (smallest.next != null) pq.offer(smallest.next);
    }
    return dummy.next;
}
```

Alternative with the same complexity: **divide and conquer** — pairwise
merge the k lists like merge sort's merge step (merge list1+list2,
list3+list4, ... then merge those results, recursively). Also O(N log k),
O(log k) recursion depth, no heap needed — good follow-up to mention.

## Pattern / technique
**K-way merge via min-heap.** Whenever you need the overall-next-smallest
element across k already-sorted sources, a size-k heap is the standard
tool (same idea powers external merge sort, merging k sorted files,
"smallest range covering elements from k lists", etc.).

## Notes for next review
Be ready to code the divide-and-conquer version too if asked for an
alternative to heaps — interviewers sometimes want to see you don't rely
on `PriorityQueue` as a crutch.
