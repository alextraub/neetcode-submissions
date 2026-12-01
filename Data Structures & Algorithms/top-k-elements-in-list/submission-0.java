class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> counts = new HashMap<>();
        List<Integer>[] freqs = new List[nums.length + 1];

        // initialize buckets
        for (int i=0; i<freqs.length; ++i) {
            freqs[i] = new ArrayList<>();
        }

        // Collect counts
        for (int n : nums) {
            counts.put(n, 1 + counts.getOrDefault(n, 0));
        }

        // Populate buckets
        for (Map.Entry<Integer, Integer> entry : counts.entrySet()) {
            freqs[entry.getValue()].add(entry.getKey());
        }

        int[] result = new int[k];
        int cur = 0;
        for (int i=freqs.length - 1; i >= 0; --i) {
            for (int n : freqs[i]) {
                result[cur++] = n;
                if (cur == k) return result;
            }
        }

        return result;
    }
}
