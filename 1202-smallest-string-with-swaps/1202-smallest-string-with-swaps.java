class Solution {
    int[] p;
    int find(int x) {
        while (p[x] != x) x = p[x] = p[p[x]];
        return x;
    }
    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        p = new int[n];
        for (int i = 0; i < n; i++) p[i] = i;
        for (List<Integer> e : pairs) {
            int a = find(e.get(0)), b = find(e.get(1));
            if (a != b) p[a] = b;
        }
        char[] c = s.toCharArray();
        int[][] cnt = new int[n][];
        for (int i = 0; i < n; i++) {
            int r = find(i);
            if (cnt[r] == null) cnt[r] = new int[26];
            cnt[r][c[i] - 'a']++;
        }
        int[] ptr = new int[n];
        for (int i = 0; i < n; i++) {
            int r = find(i);
            int[] f = cnt[r];
            int k = ptr[r];
            while (f[k] == 0) k++;
            f[k]--;
            ptr[r] = k;
            c[i] = (char) ('a' + k);
        }
        return new String(c);
    }
}
