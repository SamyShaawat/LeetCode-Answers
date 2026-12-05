class Solution {
    public String resultingString(String s) {
        char[] st = new char[s.length()];
        int top = 0;
        for (int i = 0, n = s.length(); i < n; i++) {
            char c = s.charAt(i);
            if (top > 0) {
                int d = Math.abs(st[top - 1] - c);
                if (d == 1 || d == 25) { top--; continue; }
            }
            st[top++] = c;
        }
        return new String(st, 0, top);
    }
}