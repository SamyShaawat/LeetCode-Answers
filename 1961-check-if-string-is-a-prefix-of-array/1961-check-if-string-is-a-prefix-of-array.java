class Solution {
    public boolean isPrefixString(String s, String[] words) {
        int i = 0, n = s.length();
        for (String w : words) {
            if (!s.startsWith(w, i)) return false;
            i += w.length();
            if (i == n) return true;
        }
        return false;
    }
}
