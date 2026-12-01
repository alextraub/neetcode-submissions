class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }

        int offset = 'a';

        int[] diff = new int[26];

        for (int i=0; i<s.length(); ++i) {
            int sCharIndex = s.codePointAt(i) - offset;
            int tCharIndex = t.codePointAt(i) - offset;

            diff[sCharIndex]++;
            diff[tCharIndex]--;
        }

        for (int count : diff) {
            if (count != 0) {
                return false;
            }
        }

        return true;
    }
}
