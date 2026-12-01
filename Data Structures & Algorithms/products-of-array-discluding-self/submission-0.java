class Solution {
    public int[] productExceptSelf(int[] nums) {
        int[] result = new int[nums.length];

        int zeroPsn = -1;
        for (int i=0; i<nums.length; ++i) {
            if (nums[i] != 0) continue;

            // Edge case 1: 2 0s exist in the array, so every result value will be 0
            if (zeroPsn >= 0) return result;
            zeroPsn = i;
        }

        int product = 1;
        for (int i=0; i<nums.length; ++i) {
            if (i == zeroPsn) continue; // don't include a 0 in full product
            product *= nums[i];
        }

        if (zeroPsn != -1) {
            result[zeroPsn] = product;
            return result;
        }

        // All elements are non-zero
        for (int i=0; i<nums.length; ++i) {
            result[i] = product / nums[i];
        }


        return result;
    }
}  
