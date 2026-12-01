class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> values = Arrays.stream(nums).boxed().collect(Collectors.toSet());

        int maxLen = 0;

        for (int n : values) {
            if (values.contains(n-1)) continue;
            int c = 1;
            while (values.contains(c + n)) {
                ++c;
            }
            maxLen = Math.max(maxLen, c);
        }

        return maxLen;
    }
}
