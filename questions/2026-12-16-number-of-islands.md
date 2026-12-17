---
date: 2026-12-16
topic: dsa
pattern: graph-traversal (dfs/bfs) / union-find
companies: Amazon, Microsoft, Google, Flipkart, Zoho
status: open
next_review: 2026-12-19
solution: ../solutions/NumberOfIslands.java
---

## Question
Given an `m x n` 2D binary grid (`'1'` = land, `'0'` = water), return the
number of **islands** (connected groups of `1`s, 4-directionally
connected, surrounded by water).

## Brute force
There isn't really a slower-than-traversal "brute force" here — the
naive instinct (checking every cell against every other cell for
connectivity) is actually worse than just traversing, so the baseline
*is* a full grid scan + flood fill:
- **Time:** O(rows × cols) · **Space:** O(rows × cols) worst case
  (recursion stack for a grid that's all land)

## Optimized
Same traversal, but there are 3 standard ways to implement the flood
fill — know all three, interviewers like to ask you to redo it
iteratively or with Union-Find as a follow-up:

**DFS (recursive)** — simplest to write:
```java
public int numIslands(char[][] grid) {
    int count = 0;
    for (int r = 0; r < grid.length; r++) {
        for (int c = 0; c < grid[0].length; c++) {
            if (grid[r][c] == '1') {
                count++;
                dfs(grid, r, c);
            }
        }
    }
    return count;
}
private void dfs(char[][] grid, int r, int c) {
    if (r < 0 || c < 0 || r >= grid.length || c >= grid[0].length
        || grid[r][c] != '1') return;
    grid[r][c] = '0'; // mark visited
    dfs(grid, r+1, c); dfs(grid, r-1, c);
    dfs(grid, r, c+1); dfs(grid, r, c-1);
}
```

**BFS (iterative, queue)** — avoids recursion stack overflow on huge grids.

**Union-Find** — union every land cell with its land neighbors (right,
down only, to avoid double work); answer = number of distinct roots.
Better when islands can be updated incrementally (e.g. "number of
islands II" where land is added one cell at a time over time) —
O(α(n)) per union, near O(1).

- **Time:** O(rows × cols) for DFS/BFS; O(rows × cols × α(rows×cols))
  for Union-Find (practically linear)
- **Space:** O(rows × cols) worst case for DFS/BFS recursion/queue;
  O(rows × cols) for Union-Find's parent array

## Pattern / technique
**Flood fill / connected components on an implicit grid graph.** Treat
each cell as a graph node with up to 4 edges to its neighbors; "number
of islands" = number of connected components. The same shape answers
"max area of island", "surrounded regions", "number of distinct
islands", "pacific atlantic water flow".

## Notes for next review
If asked to do it **without mutating the input grid**, use a separate
`visited[][]` boolean array instead of overwriting `'1'` → `'0'`.
Also be ready for the Union-Find follow-up ("islands II" — streaming
land additions).
