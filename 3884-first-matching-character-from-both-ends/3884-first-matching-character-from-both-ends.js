/**
 * @param {string} s
 * @return {number}
 */
var firstMatchingIndex = function(s) {
    const n = s.length - 1;
    for (let i = 0, h = (n + 2) >> 1; i < h; i++)
        if (s.charCodeAt(i) === s.charCodeAt(n - i)) return i;
    return -1;
};
