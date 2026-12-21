/**
 * @param {string} s1
 * @param {string} s2
 * @return {boolean}
 */
var possiblyEquals = function(s1, s2) {
    const n1 = s1.length, n2 = s2.length;
    const isD = c => c <= '9';
    const parse = (s) => {
        const n = s.length, r = new Array(n + 1).fill(null);
        for (let i = 0; i < n; ++i) {
            if (!isD(s[i])) continue;
            const lst = [];
            for (let k = i, v = 0; k < n && isD(s[k]); ) {
                v = v * 10 + (s.charCodeAt(k) - 48);
                lst.push([++k, v]);
            }
            r[i] = lst;
        }
        return r;
    };
    const r1 = parse(s1), r2 = parse(s2);
    let tot2 = 0;
    for (let j = 0; j < n2; ++j)
        if (r2[j] && (j === 0 || !isD(s2[j - 1]))) tot2 += r2[j][r2[j].length - 1][1];
    // quick DFS with a small budget: finds most "true" answers early
    const seen = new Set(), st = [[0, 0, 0]];
    for (let budget = 300; st.length && budget; ) {
        const [i, j, d] = st.pop();
        const key = (i * 41 + j) * 40000 + d + 20000;
        if (seen.has(key)) continue;
        seen.add(key); --budget;
        if (r1[i]) { for (const [k, v] of r1[i]) st.push([k, j, d + v]); }
        else if (r2[j]) { for (const [k, v] of r2[j]) st.push([i, k, d - v]); }
        else if (d > 0) { if (j < n2) st.push([i, j + 1, d - 1]); }
        else if (d < 0) { if (i < n1) st.push([i + 1, j, d + 1]); }
        else if (i < n1) { if (j < n2 && s1[i] === s2[j]) st.push([i + 1, j + 1, 0]); }
        else if (j === n2) return true;
    }
    if (!st.length) return false;
    // bitset DP: bit (d + off) of dp[i][j] means difference d is reachable
    const off = BigInt(tot2 + n2 + 1);
    const Z = 1n << off, NEG = Z - 1n, POS = -(Z << 1n);
    const dp = Array.from({ length: n1 + 1 }, () => new Array(n2 + 1).fill(0n));
    dp[0][0] = Z;
    for (let i = 0; i <= n1; ++i) {
        const row = dp[i];
        for (let j = 0; j <= n2; ++j) {
            const S = row[j];
            if (!S) continue;
            if (r1[i]) { for (const [k, v] of r1[i]) dp[k][j] |= S << BigInt(v); continue; }
            if (r2[j]) { for (const [k, v] of r2[j]) row[k] |= S >> BigInt(v); continue; }
            if (j < n2) {
                const p = S & POS;
                if (p) row[j + 1] |= p >> 1n;
                if (i < n1 && s1[i] === s2[j] && (S & Z)) dp[i + 1][j + 1] |= Z;
            } else if (i === n1) return (S & Z) !== 0n;
            if (i < n1) {
                const q = S & NEG;
                if (q) dp[i + 1][j] |= q << 1n;
            }
        }
    }
    return false;
};
