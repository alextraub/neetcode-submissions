class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> counts = new HashMap<>();

        for (int n : nums) {
            counts.put(n, 1 + counts.getOrDefault(n, 0));
        }

        List<Integer>[] freqs = new List[nums.length + 1];
        for (int i=0; i<freqs.length; ++i) {
            freqs[i] = new ArrayList<>();
        }

        for (Map.Entry<Integer, Integer> entry : counts.entrySet()) {
            freqs[entry.getValue()].add(entry.getKey());
        }

        int index = 0;
        int[] results = new int[k];
        for (int i=freqs.length - 1; i>=0; --i) {
            if (index >= k) return results;
            for (int n : freqs[i]) {
                results[index++] = n;
                if (index >= k) return results;
            }
        }

        return results;
    }
}
