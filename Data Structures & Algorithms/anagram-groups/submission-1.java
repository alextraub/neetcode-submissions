class Solution {
    public String serailizeCountsArray(int[] counts) {
        if (counts.length == 0) {
            return "";
        }
        
        StringBuilder builder = new StringBuilder(counts.length * 2);
        builder.append(counts[0]);

        for (int i=1; i<counts.length; ++i) {
            builder.append(',');
            builder.append(counts[i]);
        }

        return builder.toString();
    }

    public int[] getCounts(String s) {
        int[] result = new int[26];
        int offset = 'a';

        for (int i=0; i<s.length(); ++i) {
            result[s.codePointAt(i) - offset]++;
        }

        return result;
    }

    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> groups = new HashMap<>();

        for (String s : strs) {
            String groupKey = this.serailizeCountsArray(this.getCounts(s));
            if (groups.containsKey(groupKey)) {
                groups.get(groupKey).add(s);
            } else {
                List<String> newGroup = new ArrayList<>();
                newGroup.add(s);
                groups.put(groupKey, newGroup);
            }
        }

        return new ArrayList<List<String>>(groups.values());
    }
}
