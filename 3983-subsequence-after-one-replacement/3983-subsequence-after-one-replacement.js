/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
var canMakeSubsequence = function(s, t) {
    const n = s.length, m = t.length;
    if (n > m) return false;
    const suf = new Int32Array(n + 1).fill(-1);
    suf[n] = m;
    for (let i = n - 1, j = m - 1; i >= 0; --i) {
        const c = s.charCodeAt(i);
        while (j >= 0 && t.charCodeAt(j) !== c) --j;
        if (j < 0) break;
        suf[i] = j--;
    }
    for (let i = 0, p = 0; i < n; ++i) {
        if (p < suf[i + 1]) return true;
        const c = s.charCodeAt(i);
        while (p < m && t.charCodeAt(p) !== c) ++p;
        if (p === m) return false;
        ++p;
    }
    return true;
};
