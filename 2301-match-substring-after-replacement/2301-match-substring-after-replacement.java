class Solution {
    public boolean matchReplacement(String s, String sub, char[][] mappings) {
        int n = s.length(), m = sub.length();
        if (m > n) return false;
        if (s.contains(sub)) return true;
        int W = (n + 63) >>> 6;
        long[][] pos = new long[128][];
        for (int i = 0; i < n; ++i) {
            char c = s.charAt(i);
            if (pos[c] == null) pos[c] = new long[W];
            pos[c][i >>> 6] |= 1L << i;
        }
        StringBuilder[] can = new StringBuilder[128];
        for (char[] p : mappings) {
            if (can[p[0]] == null) can[p[0]] = new StringBuilder();
            can[p[0]].append(p[1]);
        }
        long[][] q = new long[128][];
        long[] r = new long[W];
        for (int i = 0; i <= n - m; ++i) r[i >>> 6] |= 1L << i;
        for (int j = 0; j < m; ++j) {
            char c = sub.charAt(j);
            long[] a = q[c];
            if (a == null) {
                a = q[c] = new long[W];
                if (pos[c] != null) for (int w = 0; w < W; ++w) a[w] |= pos[c][w];
                if (can[c] != null)
                    for (int t = 0; t < can[c].length(); ++t) {
                        long[] p = pos[can[c].charAt(t)];
                        if (p != null) for (int w = 0; w < W; ++w) a[w] |= p[w];
                    }
            }
            int k = j >>> 6, b = j & 63;
            long any = 0;
            for (int w = 0; w + k < W; ++w) {
                long v = a[w + k] >>> b;
                if (b != 0 && w + k + 1 < W) v |= a[w + k + 1] << (64 - b);
                r[w] &= v;
                any |= r[w];
            }
            for (int w = Math.max(0, W - k); w < W; ++w) r[w] = 0;
            if (any == 0) return false;
        }
        return true;
    }
}