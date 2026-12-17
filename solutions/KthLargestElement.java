import java.util.PriorityQueue;

// 2026-12-15 — see questions/2026-12-15-kth-largest-element.md
public class KthLargestElement {

    // Option A: min-heap of size k — O(n log k)
    public static int findKthLargestHeap(int[] nums, int k) {
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int n : nums) {
            minHeap.offer(n);
            if (minHeap.size() > k) minHeap.poll();
        }
        return minHeap.peek();
    }

    // Option B: quickselect — O(n) average
    public static int findKthLargestQuickselect(int[] nums, int k) {
        int target = nums.length - k;
        int lo = 0, hi = nums.length - 1;
        while (true) {
            int p = partition(nums, lo, hi);
            if (p == target) return nums[p];
            else if (p < target) lo = p + 1;
            else hi = p - 1;
        }
    }

    private static int partition(int[] nums, int lo, int hi) {
        int pivot = nums[hi], i = lo;
        for (int j = lo; j < hi; j++) {
            if (nums[j] < pivot) {
                swap(nums, i, j);
                i++;
            }
        }
        swap(nums, i, hi);
        return i;
    }

    private static void swap(int[] nums, int i, int j) {
        int tmp = nums[i];
        nums[i] = nums[j];
        nums[j] = tmp;
    }

    public static void main(String[] args) {
        System.out.println(findKthLargestHeap(new int[]{3, 2, 1, 5, 6, 4}, 2));        // 5
        System.out.println(findKthLargestQuickselect(new int[]{3, 2, 1, 5, 6, 4}, 2)); // 5
        System.out.println(findKthLargestQuickselect(new int[]{3, 2, 3, 1, 2, 4, 5, 5, 6}, 4)); // 4
    }
}
