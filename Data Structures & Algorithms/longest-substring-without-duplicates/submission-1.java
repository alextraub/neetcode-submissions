class Solution {
    public int lengthOfLongestSubstring(String s) {
        if (s.length() < 2) return s.length();

        int maxLen = 0;
        int start = 0;
        Map<Character, Integer> seen = new HashMap<>();

        for (int i=0; i<s.length(); ++i) {
            char c = s.charAt(i);
            if (seen.containsKey(c)) {
                start = Math.max(start, seen.get(s.charAt(i)) + 1);
            }
            maxLen = Math.max(maxLen, (i-start)+1);
            seen.put(c, i);
        }

        return maxLen;
    }
}
