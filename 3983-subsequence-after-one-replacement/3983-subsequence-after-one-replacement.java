class Solution {
    public boolean canMakeSubsequence(String s, String t) {
        int n = s.length(), m = t.length();
        if (n > m) return false;
        char[] a = s.toCharArray(), b = t.toCharArray();
        int[] suf = new int[n + 1];
        java.util.Arrays.fill(suf, -1);
        suf[n] = m;
        for (int i = n - 1, j = m - 1; i >= 0; --i) {
            while (j >= 0 && b[j] != a[i]) --j;
            if (j < 0) break;
            suf[i] = j--;
        }
        for (int i = 0, p = 0; i < n; ++i) {
            if (p < suf[i + 1]) return true;
            while (p < m && b[p] != a[i]) ++p;
            if (p == m) return false;
            ++p;
        }
        return true;
    }
}
