class Solution {
    public int maxArea(int[] heights) {
        int maxAmt = 0;
        int l = 0, r = heights.length - 1;

        while (l < r) {
            maxAmt = Math.max(maxAmt, (r-l)*(Math.min(heights[l], heights[r])));
            if (heights[l] < heights[r]) {
                ++l;
            } else {
                --r;
            }
        }

        return maxAmt;
    }
}
