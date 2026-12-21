import java.math.BigInteger;

class Solution {
    public boolean possiblyEquals(String s1, String s2) {
        int n1 = s1.length(), n2 = s2.length();
        int[][][] r1 = parse(s1), r2 = parse(s2);
        int tot2 = 0;
        for (int j = 0; j < n2; ++j)
            if (r2[j] != null && (j == 0 || !Character.isDigit(s2.charAt(j - 1))))
                tot2 += r2[j][r2[j].length - 1][1];
        // quick DFS with a small budget: finds most "true" answers early
        HashSet<Long> seen = new HashSet<>();
        ArrayDeque<int[]> st = new ArrayDeque<>();
        st.push(new int[]{0, 0, 0});
        for (int budget = 300; !st.isEmpty() && budget > 0;) {
            int[] t = st.pop();
            int i = t[0], j = t[1], d = t[2];
            if (!seen.add(((long) (i * 41 + j) << 32) | (d & 0xffffffffL))) continue;
            --budget;
            if (r1[i] != null) {
                for (int[] kv : r1[i]) st.push(new int[]{kv[0], j, d + kv[1]});
            } else if (r2[j] != null) {
                for (int[] kv : r2[j]) st.push(new int[]{i, kv[0], d - kv[1]});
            } else if (d > 0) {
                if (j < n2) st.push(new int[]{i, j + 1, d - 1});
            } else if (d < 0) {
                if (i < n1) st.push(new int[]{i + 1, j, d + 1});
            } else if (i < n1) {
                if (j < n2 && s1.charAt(i) == s2.charAt(j)) st.push(new int[]{i + 1, j + 1, 0});
            } else if (j == n2) return true;
        }
        if (st.isEmpty()) return false;
        // bitset DP: bit (d + off) of dp[i][j] means difference d is reachable
        int off = tot2 + n2 + 1;
        BigInteger Z = BigInteger.ONE.shiftLeft(off);
        BigInteger NEG = Z.subtract(BigInteger.ONE);
        BigInteger POS = Z.shiftLeft(1).negate();
        BigInteger[][] dp = new BigInteger[n1 + 1][n2 + 1];
        for (BigInteger[] row : dp) Arrays.fill(row, BigInteger.ZERO);
        dp[0][0] = Z;
        for (int i = 0; i <= n1; ++i) {
            for (int j = 0; j <= n2; ++j) {
                BigInteger S = dp[i][j];
                if (S.signum() == 0) continue;
                if (r1[i] != null) {
                    for (int[] kv : r1[i]) dp[kv[0]][j] = dp[kv[0]][j].or(S.shiftLeft(kv[1]));
                    continue;
                }
                if (r2[j] != null) {
                    for (int[] kv : r2[j]) dp[i][kv[0]] = dp[i][kv[0]].or(S.shiftRight(kv[1]));
                    continue;
                }
                if (j < n2) {
                    BigInteger p = S.and(POS);
                    if (p.signum() != 0) dp[i][j + 1] = dp[i][j + 1].or(p.shiftRight(1));
                    if (i < n1 && s1.charAt(i) == s2.charAt(j) && S.testBit(off)) dp[i + 1][j + 1] = dp[i + 1][j + 1].or(Z);
                } else if (i == n1) return S.testBit(off);
                if (i < n1) {
                    BigInteger q = S.and(NEG);
                    if (q.signum() != 0) dp[i + 1][j] = dp[i + 1][j].or(q.shiftLeft(1));
                }
            }
        }
        return false;
    }

    private int[][][] parse(String s) {
        int n = s.length();
        int[][][] r = new int[n + 1][][];
        for (int i = 0; i < n; ++i) {
            if (!Character.isDigit(s.charAt(i))) continue;
            int len = 0;
            while (i + len < n && Character.isDigit(s.charAt(i + len))) ++len;
            r[i] = new int[len][];
            for (int k = i, v = 0; k < i + len; ) {
                v = v * 10 + (s.charAt(k) - '0');
                r[i][k - i] = new int[]{++k, v};
            }
        }
        return r;
    }
}
