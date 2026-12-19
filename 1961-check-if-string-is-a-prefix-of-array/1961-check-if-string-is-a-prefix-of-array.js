/**
 * @param {string} s
 * @param {string[]} words
 * @return {boolean}
 */
var isPrefixString = function(s, words) {
    let i = 0;
    const n = s.length;
    for (const w of words) {
        if (!s.startsWith(w, i)) return false;
        i += w.length;
        if (i === n) return true;
    }
    return false;
};
