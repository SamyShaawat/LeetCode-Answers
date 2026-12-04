class Solution {
    public int firstMatchingIndex(String s) {
        int n = s.length() - 1;
        for (int i = 0, h = (n + 2) >> 1; i < h; i++)
            if (s.charAt(i) == s.charAt(n - i)) return i;
        return -1;
    }
}
