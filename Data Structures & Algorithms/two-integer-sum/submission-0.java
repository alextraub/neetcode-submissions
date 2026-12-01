class Solution {
    public int[] twoSum(int[] nums, int target) {
        int[] result = new int[2];
        Map<Integer, Integer> candidates = new HashMap<>();

        for (int i=0; i<nums.length; ++i) {
            if (candidates.containsKey(target - nums[i])) {
                return new int[]{ candidates.get(target - nums[i]), i };
            }
            candidates.put(nums[i], i);
        }

        return result;
    }
}
