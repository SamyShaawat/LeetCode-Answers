/**
 * @param {string} s
 * @return {string}
 */
var resultingString = function(s) {
    const n = s.length, st = new Uint8Array(n);
    let top = 0;
    for (let i = 0; i < n; i++) {
        const c = s.charCodeAt(i);
        if (top > 0) {
            const d = Math.abs(st[top - 1] - c);
            if (d === 1 || d === 25) { top--; continue; }
        }
        st[top++] = c;
    }
    return new TextDecoder().decode(st.subarray(0, top));
};