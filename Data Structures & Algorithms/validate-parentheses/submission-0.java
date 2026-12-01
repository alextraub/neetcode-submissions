class Solution {
    public boolean isValid(String s) {
        Stack<Character> stack = new Stack<>();

        for (int i=0; i<s.length(); ++i) {
            char c = s.charAt(i);

            if (c == '(' || c == '[' || c == '{') {
                switch (c) {
                    case '(':
                        stack.push(')');
                        break;
                    case '[':
                        stack.push(']');
                        break;
                    default:
                        stack.push('}');
                }
                continue;
            }

            if (stack.empty()) return false;
            
            if (stack.pop() != c) return false;
        }

        return stack.empty();
    }
}
