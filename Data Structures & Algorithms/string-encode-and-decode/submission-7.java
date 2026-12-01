class Solution {

    public String encode(List<String> strs) {
        StringBuilder sb = new StringBuilder();

        for (String s : strs) {
            sb.append(s.length());
            sb.append('#');
            sb.append(s);
        }

        return sb.toString();
    }

    public List<String> decode(String str) {
        List<String> result = new ArrayList<>();

        int sizeStartIndex = 0;

        for (int i=0; i<str.length(); ++i) {
            // sizeStartIndex = 3
            // i = 4
            if (str.charAt(i) != '#') {
                continue;
            }

            int size = Integer.parseInt(str.substring(sizeStartIndex, i));
            result.add(str.substring(i+1, i + size + 1));
            sizeStartIndex = i + size + 1;
            i += size;
        }
        

        return result;
    }
}
